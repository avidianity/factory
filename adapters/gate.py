"""Reference Factory v2 policy and evidence gate.

Run `plan` from a trusted base checkout inspecting candidate Git objects as data.
Run `run` on a clean merge candidate in an isolated, unprivileged worker.
"""

import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

from ledger import CHECK_ID, check as check_disk_ledger, parse_check_cell, parse_ledger_files


TIERS = ("routine", "elevated", "critical")
REVIEWS = ("project-standard", "independent", "independent-owner")
POLICY_KEYS = {"work_dir", "routine_paths", "rules", "checks"}
CHECK_KEYS = {"id", "tier", "kind", "argv", "timeout_s", "min_tests", "required_cases", "trigger_only"}
RULE_KEYS = {"pattern", "tier", "checks"}
MAX_JUNIT_BYTES = 16 * 1024 * 1024
ALLOWED_TESTCASE_STATUSES = {None, "", "run", "passed"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate_relpath(value, label):
    require(isinstance(value, str) and bool(value), f"invalid {label}")
    require("\\" not in value, f"backslashes are not allowed in {label}: {value!r}")
    require(not value.startswith("/") and not value.endswith("/"), f"{label} must be relative: {value!r}")
    parts = value.split("/")
    require(all(part and part not in {".", ".."} for part in parts), f"invalid {label} segment: {value!r}")
    require(PurePosixPath(value).as_posix() == value, f"{label} must be normalized: {value!r}")
    return value


def validate_glob(pattern):
    require(isinstance(pattern, str) and bool(pattern), "empty glob pattern")
    require("\\" not in pattern, f"backslashes are not allowed in pattern: {pattern!r}")
    require(not pattern.startswith("/") and not pattern.endswith("/"), f"pattern must be relative: {pattern!r}")
    parts = pattern.split("/")
    for part in parts:
        require(part and part not in {".", ".."}, f"invalid glob segment in pattern: {pattern!r}")
        if "**" in part:
            require(part == "**", f"'**' must be a full path segment in pattern: {pattern!r}")
    return pattern


def glob_to_regex(pattern):
    validate_glob(pattern)
    out = ["^"]
    index = 0
    length = len(pattern)
    while index < length:
        if pattern[index : index + 3] == "**/":
            out.append("(?:[^/]+/)*")
            index += 3
        elif pattern[index : index + 2] == "**":
            out.append(".*")
            index += 2
        elif pattern[index] == "*":
            out.append("[^/]*")
            index += 1
        elif pattern[index] == "?":
            out.append("[^/]")
            index += 1
        else:
            out.append(re.escape(pattern[index]))
            index += 1
    out.append("$")
    return re.compile("".join(out))


def glob_match(path, pattern):
    return glob_to_regex(pattern).fullmatch(path) is not None


def git(repo, *args):
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise ValueError(f"git command failed ({' '.join(args)}): {detail}")
    return result.stdout


def revision(repo, ref):
    return git(repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode("utf-8").strip()


def git_blob_bytes(repo, commit, relpath):
    listing = git(repo, "ls-tree", "-z", commit, "--", relpath).decode("utf-8")
    entries = [entry for entry in listing.split("\0") if entry]
    require(len(entries) == 1, f"missing {relpath} in {commit}")
    meta, found_path = entries[0].split("\t", 1)
    mode, obj_type, _ = meta.split(" ", 2)
    require(found_path == relpath, f"unexpected tree entry for {relpath}")
    require(obj_type == "blob" and mode in {"100644", "100755"}, f"{relpath} in {commit} must be a regular file")
    return git(repo, "show", f"{commit}:{relpath}")


def committed_ledger(repo, commit, work_dir):
    listing = git(repo, "ls-tree", "-r", "-z", commit, "--", work_dir).decode("utf-8")
    prefix = work_dir + "/"
    files = {}
    for entry in listing.split("\0"):
        if not entry:
            continue
        meta, path = entry.split("\t", 1)
        mode, obj_type, _ = meta.split(" ", 2)
        if not path.startswith(prefix):
            continue
        require(obj_type == "blob" and mode in {"100644", "100755"}, f"non-regular file in {work_dir}: {path}")
        if path.endswith(".md"):
            files[path[len(prefix) :]] = git(repo, "show", f"{commit}:{path}").decode("utf-8")
    require(
        {"ledger.md", "done.md", "notes.md"} <= files.keys(),
        f"ledger missing from {commit}; adopt on trusted base first",
    )
    return parse_ledger_files(files, f"{commit[:12]}:{work_dir}")


def load_policy(path):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), f"invalid policy file: {path}")
    raw = path.read_bytes()
    policy = json.loads(raw.decode("utf-8"))
    require(isinstance(policy, dict), "policy must be a JSON object")
    require(set(policy.keys()) == POLICY_KEYS, f"policy keys must be exactly {sorted(POLICY_KEYS)}")

    validate_relpath(policy["work_dir"], "work_dir")
    require(isinstance(policy["routine_paths"], list), "routine_paths must be a list")
    for pattern in policy["routine_paths"]:
        validate_glob(pattern)

    require(isinstance(policy["checks"], list) and policy["checks"], "checks must be a non-empty list")
    catalog = {}
    for check in policy["checks"]:
        require(isinstance(check, dict), "check entry must be an object")
        require(set(check.keys()) <= CHECK_KEYS, f"unexpected keys in check: {sorted(set(check.keys()) - CHECK_KEYS)}")
        cid = check.get("id")
        require(isinstance(cid, str) and re.fullmatch(CHECK_ID, cid) and cid not in catalog, f"invalid or duplicate check: {cid!r}")
        require(check.get("tier") in TIERS, f"invalid tier for check {cid}")
        kind = check.get("kind")
        require(kind in {"command", "junit"}, f"invalid kind for check {cid}")
        argv = check.get("argv")
        require(isinstance(argv, list) and argv and all(isinstance(arg, str) and arg for arg in argv), f"invalid argv for check {cid}")
        timeout_s = check.get("timeout_s")
        require(type(timeout_s) is int and 0 < timeout_s <= 3600, f"invalid timeout_s for check {cid}")
        trigger_only = check.get("trigger_only", False)
        require(type(trigger_only) is bool, f"invalid trigger_only for check {cid}")
        if kind == "junit":
            min_tests = check.get("min_tests")
            require(type(min_tests) is int and min_tests > 0, f"junit check requires positive min_tests: {cid}")
            require(any("{report}" in arg for arg in argv), f"junit check requires '{{report}}' placeholder in argv: {cid}")
            required_cases = check.get("required_cases", [])
            require(isinstance(required_cases, list), f"invalid required_cases for check {cid}")
            for case in required_cases:
                require(isinstance(case, str) and "::" in case, f"invalid required case {case!r} in check {cid}")
                classname, name = case.split("::", 1)
                require(bool(classname) and bool(name), f"invalid required case {case!r} in check {cid}")
        else:
            require("min_tests" not in check and "required_cases" not in check, f"command check cannot set junit fields: {cid}")
        catalog[cid] = check

    require(
        any(c["tier"] == "routine" and not c.get("trigger_only", False) for c in catalog.values()),
        "at least one non-trigger baseline routine check is required",
    )

    require(isinstance(policy["rules"], list), "rules must be a list")
    for rule in policy["rules"]:
        require(isinstance(rule, dict), "rule entry must be an object")
        require(set(rule.keys()) <= RULE_KEYS, f"unexpected keys in rule: {sorted(set(rule.keys()) - RULE_KEYS)}")
        validate_glob(rule.get("pattern"))
        require(rule.get("tier") in TIERS, f"invalid tier in rule: {rule.get('pattern')!r}")
        rule_checks = rule.get("checks", [])
        require(isinstance(rule_checks, list) and all(isinstance(cid, str) and cid in catalog for cid in rule_checks), f"invalid checks in rule: {rule.get('pattern')!r}")

    return policy, catalog, hashlib.sha256(raw).hexdigest()


def make_plan(repo, base, head, policy_path, policy_relpath="policy.json"):
    validate_relpath(policy_relpath, "policy_relpath")
    policy, catalog, digest = load_policy(policy_path)
    base_sha = revision(repo, base)
    head_sha = revision(repo, head)

    ancestry = subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", base_sha, head_sha])
    require(ancestry.returncode == 0, "base is not an ancestor of head; test a combined merge candidate")

    base_policy_bytes = git_blob_bytes(repo, base_sha, policy_relpath)
    require(
        hashlib.sha256(base_policy_bytes).hexdigest() == digest,
        f"trusted policy does not match {policy_relpath} on base commit",
    )

    changed_raw = git(repo, "diff", "--no-renames", "--name-only", "-z", base_sha, head_sha, "--").decode("utf-8")
    changed = sorted(path for path in changed_raw.split("\0") if path)

    before_milestones, before_units, before_notes = committed_ledger(repo, base_sha, policy["work_dir"])
    after_milestones, after_units, after_notes = committed_ledger(repo, head_sha, policy["work_dir"])

    routine_matchers = [glob_to_regex(pattern) for pattern in policy["routine_paths"]]
    rule_matchers = [(glob_to_regex(rule["pattern"]), rule) for rule in policy["rules"]]

    tier = 0
    reasons = []
    selected = set()

    for path in changed:
        rank = 0 if any(matcher.fullmatch(path) for matcher in routine_matchers) else 1
        if path == policy_relpath:
            rank = 2
        for matcher, rule in rule_matchers:
            if matcher.fullmatch(path):
                rank = max(rank, TIERS.index(rule["tier"]))
                selected.update(rule.get("checks", []))
        tier = max(tier, rank)
        reasons.append({"path": path, "tier": TIERS[rank]})

    removed_milestones = sorted(before_milestones.keys() - after_milestones.keys())
    removed_units = sorted(before_units.keys() - after_units.keys())
    if removed_milestones or removed_units:
        tier = 2
        reasons.append({"scope": "milestone or unit removed"})

    for key, row in after_units.items():
        status, note = row[2], row[5]
        old = before_units.get(key)
        if status in {"removed", "n/a"} and (old != row or before_notes.get(note) != after_notes.get(note)):
            tier = 2
            reasons.append({"scope": f"new or changed exclusion: {key}"})
        if old and (old[1] != row[1] or (old[2] in {"removed", "n/a"} and old != row)):
            tier = 2
            reasons.append({"scope": f"unit reassignment or exclusion change: {key}"})
        if status not in {"removed", "n/a"}:
            cid = parse_check_cell(row[4], status == "verified", f"unit:{key}")
            require(cid in catalog, f"unregistered check: {cid}")
            if old and old[2] not in {"removed", "n/a"}:
                old_cid = parse_check_cell(old[4], old[2] == "verified", f"base-unit:{key}")
                if old_cid != cid:
                    tier = 2
                    reasons.append({"scope": f"changed unit check: {key}"})
            if status == "verified":
                if old and old[2] == "verified" and old[5] != note:
                    tier = 2
                    reasons.append({"scope": f"changed verified-unit note reference: {key}"})
                if note != "-" and before_notes.get(note) != after_notes.get(note):
                    tier = 2
                    reasons.append({"scope": f"changed verified-unit note: {key}"})
                if old != row:
                    tier = max(tier, 1)
                    require(catalog[cid]["kind"] == "junit", f"verification requires junit check: {cid}")
                    selected.add(cid)

    for key, row in after_milestones.items():
        old = before_milestones.get(key)
        if old and old[1:3] != row[1:3]:
            tier = 2
            reasons.append({"scope": f"changed milestone acceptance: {key}"})
        cid = parse_check_cell(row[4], row[3] == "done", f"milestone:{key}")
        require(cid in catalog, f"unregistered check: {cid}")
        if old:
            old_cid = parse_check_cell(old[4], old[3] == "done", f"base-milestone:{key}")
            if old_cid != cid:
                tier = 2
                reasons.append({"scope": f"changed milestone check: {key}"})
        if row[3] == "done" and old != row:
            tier = max(tier, 1)
            require(catalog[cid]["kind"] == "junit", f"milestone closure requires junit check: {cid}")
            selected.add(cid)

    tier = max([tier] + [TIERS.index(catalog[cid]["tier"]) for cid in selected])
    selected.update(
        check["id"]
        for check in catalog.values()
        if TIERS.index(check["tier"]) <= tier and not check.get("trigger_only", False)
    )

    plan = {
        "base": base_sha,
        "head": head_sha,
        "policy_path": policy_relpath,
        "policy_sha256": digest,
        "tier": TIERS[tier],
        "review": REVIEWS[tier],
        "reasons": reasons,
        "checks": sorted(selected),
    }
    return plan, catalog


def verify_junit_report(path, config):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), f"missing or invalid JUnit report: {path}")
    require(path.stat().st_size <= MAX_JUNIT_BYTES, "JUnit report exceeds 16 MiB limit")
    raw = path.read_bytes()
    upper = raw.upper()
    require(b"<!DOCTYPE" not in upper and b"<!ENTITY" not in upper, "DTD and XML entities are not allowed")

    root = ET.fromstring(raw)
    require(root.tag in {"testsuite", "testsuites"}, f"unexpected JUnit root element: {root.tag}")

    for element in root.iter():
        if element.tag in {"testsuite", "testsuites"}:
            require(
                element.get("failures", "0") == "0" and element.get("errors", "0") == "0",
                "JUnit suite reports failures or errors",
            )

    cases = list(root.iter("testcase"))
    failed = [
        case
        for case in cases
        if case.find("failure") is not None
        or case.find("error") is not None
        or case.get("status") not in ALLOWED_TESTCASE_STATUSES
    ]
    require(not failed, "JUnit report contains failing, errored, or non-run test cases")

    skipped = [case for case in cases if case.find("skipped") is not None]
    passed = [case for case in cases if case not in skipped]
    require(all(case.get("classname") and case.get("name") for case in passed), "passing test case lacks classname or name")

    names = {f"{case.get('classname')}::{case.get('name')}" for case in passed}
    require(
        len(names) >= config["min_tests"],
        f"too few distinct executed passing tests: got {len(names)}, need {config['min_tests']}",
    )
    missing = sorted(set(config.get("required_cases", [])) - names)
    require(not missing, f"required test cases missing or skipped: {', '.join(missing)}")

    return {
        "passed_tests": len(passed),
        "distinct_passed_tests": len(names),
        "skipped_tests": len(skipped),
        "report_sha256": hashlib.sha256(raw).hexdigest(),
    }


def require_clean_checkout(repo, expected_head, message):
    require(
        revision(repo, "HEAD") == expected_head
        and not git(repo, "status", "--porcelain", "--untracked-files=all"),
        message,
    )


def run_checks(repo, plan, catalog, evidence_dir):
    repo = Path(repo).resolve()
    evidence = Path(evidence_dir).resolve()
    require_clean_checkout(repo, plan["head"], "checkout must be clean at candidate revision")
    require(not evidence.is_relative_to(repo), "evidence directory must be outside candidate repository")
    evidence.mkdir(parents=True, exist_ok=False)

    results = []
    for cid in plan["checks"]:
        check = catalog[cid]
        report = evidence / f"{cid}.xml"
        logfile = evidence / f"{cid}.log"
        argv = [arg.replace("{report}", str(report)) for arg in check["argv"]]
        start = time.monotonic()
        result = {"id": cid, "kind": check["kind"], "passed": False}
        try:
            with logfile.open("xb") as log:
                process = subprocess.run(
                    argv,
                    cwd=repo,
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    timeout=check["timeout_s"],
                    shell=False,
                )
            result["exit_code"] = process.returncode
            require(process.returncode == 0, f"command exited with status {process.returncode}")
            if check["kind"] == "junit":
                result.update(verify_junit_report(report, check))
            require_clean_checkout(repo, plan["head"], "check modified candidate checkout")
            result["passed"] = True
        except (OSError, ValueError, ET.ParseError, subprocess.TimeoutExpired) as exc:
            result["error"] = str(exc)
        result["elapsed_s"] = round(time.monotonic() - start, 3)
        results.append(result)
        if not result["passed"]:
            break

    manifest = {
        "plan": plan,
        "results": results,
        "passed": len(results) == len(plan["checks"]) and all(item["passed"] for item in results),
    }
    (evidence / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)

    ledger_cmd = sub.add_parser("ledger", help="Validate a ledger directory on disk")
    ledger_cmd.add_argument("work", type=Path, help="Directory containing ledger.md")

    for action in ("plan", "run"):
        cmd = sub.add_parser(action)
        cmd.add_argument("--repo", type=Path, required=True)
        cmd.add_argument("--base", required=True)
        cmd.add_argument("--head", required=True)
        cmd.add_argument("--trusted-policy", type=Path, required=True)
        cmd.add_argument("--policy-path", default="policy.json")
        if action == "run":
            cmd.add_argument("--evidence-dir", type=Path, required=True)

    args = parser.parse_args()
    try:
        if args.action == "ledger":
            check_disk_ledger(args.work)
            print(f"{args.work}: ledger consistent")
            return 0
        plan, catalog = make_plan(args.repo, args.base, args.head, args.trusted_policy, args.policy_path)
        output = plan if args.action == "plan" else run_checks(args.repo, plan, catalog, args.evidence_dir)
        print(json.dumps(output, indent=2))
        return 0 if args.action == "plan" or output["passed"] else 1
    except (OSError, ValueError, TypeError, KeyError, ET.ParseError) as exc:
        print(f"gate: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "adapters"))

from gate import glob_match, load_policy, make_plan, run_checks, verify_junit_report


class GlobTests(unittest.TestCase):
    def test_segment_aware_globs(self):
        self.assertTrue(glob_match("docs/a.md", "docs/*.md"))
        self.assertFalse(glob_match("docs/sub/a.md", "docs/*.md"))
        self.assertTrue(glob_match("docs/a.md", "docs/**/*.md"))
        self.assertTrue(glob_match("docs/sub/a.md", "docs/**/*.md"))
        self.assertTrue(glob_match("docs/a/b/c.md", "docs/**/*.md"))
        self.assertTrue(glob_match("tests/check.py", "**/tests/**"))
        self.assertTrue(glob_match("pkg/tests/sub/check.py", "**/tests/**"))
        self.assertFalse(glob_match("mytests/check.py", "**/tests/**"))
        self.assertTrue(glob_match("AGENTS.md", "**/AGENTS.md"))
        self.assertTrue(glob_match("sub/AGENTS.md", "**/AGENTS.md"))
        self.assertFalse(glob_match("notAGENTS.md", "**/AGENTS.md"))
        self.assertFalse(glob_match("src/clock.py", "**/package-lock.json"))
        self.assertTrue(glob_match("a/b/Cargo.lock", "**/*.lock"))
        self.assertTrue(glob_match("Cargo.lock", "**/*.lock"))

    def test_invalid_globs_rejected(self):
        for bad in ("", "/abs/path", "dir/", "a/../b", r"a\b", "src/**.py", "a//b"):
            with self.subTest(pattern=bad):
                with self.assertRaises(ValueError):
                    glob_match("a/b", bad)


class PolicyValidationTests(unittest.TestCase):
    def test_template_and_example_policies_valid(self):
        load_policy(ROOT / "templates/policy.json")
        load_policy(ROOT / "examples/project/policy.json")

    def test_invalid_policies_rejected(self):
        base = json.loads((ROOT / "examples/project/policy.json").read_text(encoding="utf-8"))
        mutations = [
            ("unknown-top-key", lambda p: p.update({"extra": True}), "policy keys"),
            ("bad-work-dir", lambda p: p.update({"work_dir": "../work"}), "invalid work_dir"),
            ("missing-baseline", lambda p: p["checks"][0].update({"tier": "elevated"}), "baseline routine"),
            ("trigger-only-baseline", lambda p: p["checks"][0].update({"trigger_only": True}), "baseline routine"),
            ("bad-timeout", lambda p: p["checks"][0].update({"timeout_s": True}), "invalid timeout_s"),
            ("command-with-min-tests", lambda p: p["checks"][0].update({"kind": "command"}), "cannot set junit"),
            ("unknown-rule-check", lambda p: p["rules"][0].update({"checks": ["missing"]}), "invalid checks"),
        ]
        for name, mutate, pattern in mutations:
            with self.subTest(case=name), tempfile.TemporaryDirectory() as tmp:
                data = json.loads(json.dumps(base))
                mutate(data)
                path = Path(tmp) / "policy.json"
                path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, pattern):
                    load_policy(path)


class JUnitReportTests(unittest.TestCase):
    def test_junit_validation(self):
        config = {"min_tests": 1, "required_cases": ["orders::retry"]}
        valid = '<testsuite failures="0" errors="0"><testcase classname="orders" name="retry"/></testsuite>'
        invalid = {
            "empty": "<testsuite/>",
            "skipped": '<testsuite><testcase classname="orders" name="retry"><skipped/></testcase></testsuite>',
            "failed": '<testsuite><testcase classname="orders" name="retry"><failure/></testcase></testsuite>',
            "error": '<testsuite><testcase classname="orders" name="retry"><error/></testcase></testsuite>',
            "bad-status": '<testsuite><testcase classname="orders" name="retry" status="notrun"/></testsuite>',
            "wrong-case": '<testsuite><testcase classname="orders" name="other"/></testsuite>',
            "suite-error": '<testsuite errors="1"><testcase classname="orders" name="retry"/></testsuite>',
            "missing-class": '<testsuite><testcase name="retry"/></testsuite>',
            "dtd": "<!DOCTYPE x><testsuite/>",
            "entity": "<!ENTITY x 'y'><testsuite/>",
        }
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "report.xml"
            report.write_text(valid, encoding="utf-8")
            result = verify_junit_report(report, config)
            self.assertEqual(result["passed_tests"], 1)
            self.assertEqual(result["distinct_passed_tests"], 1)

            for name, xml in invalid.items():
                with self.subTest(case=name):
                    report.write_text(xml, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        verify_junit_report(report, config)

            report.write_text(
                '<testsuite><testcase classname="orders" name="retry"/>'
                '<testcase classname="orders" name="retry"/></testsuite>',
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "distinct"):
                verify_junit_report(report, {"min_tests": 2})

            real_file = Path(tmp) / "real.xml"
            real_file.write_text(valid, encoding="utf-8")
            link = Path(tmp) / "link.xml"
            os.symlink(real_file, link)
            with self.assertRaisesRegex(ValueError, "invalid JUnit report"):
                verify_junit_report(link, config)


class GatePlanAndRunTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.repo = self.root / "repo"
        shutil.copytree(ROOT / "examples/project", self.repo)
        self.policy = self.root / "trusted-policy.json"
        shutil.copy2(self.repo / "policy.json", self.policy)
        self.git("init", "-q")
        self.git("config", "user.email", "tests@example.invalid")
        self.git("config", "user.name", "Gate tests")
        self.git("config", "commit.gpgsign", "false")
        self.base = self.commit("base")

    def tearDown(self):
        self.temp.cleanup()

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", str(self.repo), *args],
            stderr=subprocess.STDOUT,
            text=True,
        ).strip()

    def commit(self, message="test revision"):
        self.git("add", "-A")
        self.git("commit", "-qm", message)
        return self.git("rev-parse", "HEAD")

    def plan(self, head="HEAD"):
        return make_plan(self.repo, self.base, head, self.policy)[0]

    def test_routine_and_unknown_paths(self):
        (self.repo / "README.md").write_text("# Demo\n", encoding="utf-8")
        self.commit("routine readme")
        plan = self.plan()
        self.assertEqual(plan["tier"], "routine")
        self.assertEqual(plan["review"], "project-standard")

        (self.repo / "src/new_module.py").parent.mkdir(parents=True, exist_ok=True)
        (self.repo / "src/new_module.py").write_text("x = 1\n", encoding="utf-8")
        self.commit("unknown path")
        plan = self.plan()
        self.assertEqual(plan["tier"], "elevated")
        self.assertEqual(plan["review"], "independent")

    def test_test_edit_delete_and_rename_are_critical(self):
        test_file = self.repo / "tests/check_orders.py"
        test_file.write_text(test_file.read_text(encoding="utf-8") + "\n# edit\n", encoding="utf-8")
        self.commit("edit test")
        self.assertEqual(self.plan()["tier"], "critical")

        self.git("reset", "--hard", "-q", self.base)
        test_file.unlink()
        self.commit("delete test")
        self.assertEqual(self.plan()["tier"], "critical")

        self.git("reset", "--hard", "-q", self.base)
        self.git("mv", "tests/check_orders.py", "README.md")
        self.commit("rename test to routine path")
        self.assertEqual(self.plan()["tier"], "critical")

    def test_untrusted_policy_and_stale_branch_rejected(self):
        candidate_policy = self.repo / "policy.json"
        data = json.loads(candidate_policy.read_text(encoding="utf-8"))
        data["routine_paths"].append("**")
        candidate_policy.write_text(json.dumps(data), encoding="utf-8")
        self.commit("tamper policy")
        self.assertEqual(self.plan()["tier"], "critical")
        with self.assertRaisesRegex(ValueError, "does not match"):
            make_plan(self.repo, self.base, "HEAD", candidate_policy)

        # Divergent branch where base is not an ancestor of head must be rejected.
        self.git("checkout", "-qb", "side", self.base)
        (self.repo / "README.md").write_text("side\n", encoding="utf-8")
        side_head = self.commit("side commit")
        self.git("checkout", "-q", "-")
        (self.repo / "README.md").write_text("main\n", encoding="utf-8")
        new_base = self.commit("advance main")
        with self.assertRaisesRegex(ValueError, "not an ancestor"):
            make_plan(self.repo, new_base, side_head, self.policy)

    def test_scope_and_verified_note_changes_are_critical(self):
        # 1. New exclusion is critical.
        notes = self.repo / "work/notes.md"
        notes.write_text(notes.read_text(encoding="utf-8") + "\n## N2 Scope exclusion\nOwner excluded export.\n", encoding="utf-8")
        units = self.repo / "work/units/orders.md"
        units.write_text(units.read_text(encoding="utf-8") + "| orders/export | M1 | n/a | - | - | N2 |\n", encoding="utf-8")
        self.commit("add exclusion")
        self.assertEqual(self.plan()["tier"], "critical")

        # 2. Removing or swapping a note reference on an already verified unit is critical.
        self.git("reset", "--hard", "-q", self.base)
        units.write_text(
            units.read_text(encoding="utf-8").replace(
                "partial | Retry with same key creates a duplicate order | orders-retry | N1",
                "verified | - | PASS orders-retry: one stored order | N1",
            ),
            encoding="utf-8",
        )
        verified_base = self.commit("base with verified unit")
        units.write_text(units.read_text(encoding="utf-8").replace("| N1 |", "| - |"), encoding="utf-8")
        self.commit("strip note ref from verified unit")
        plan, _ = make_plan(self.repo, verified_base, "HEAD", self.policy)
        self.assertEqual(plan["tier"], "critical")
        self.assertTrue(any("note reference" in r.get("scope", "") for r in plan["reasons"]))

        # 3. Changing milestone acceptance criteria is critical.
        self.git("reset", "--hard", "-q", self.base)
        ledger = self.repo / "work/ledger.md"
        ledger.write_text(
            ledger.read_text(encoding="utf-8").replace(
                "One stored order per account and retry key",
                "At least one order",
            ),
            encoding="utf-8",
        )
        self.commit("weaken milestone acceptance")
        self.assertEqual(self.plan()["tier"], "critical")

        # 4. Editing a note referenced by a verified unit is critical.
        self.git("reset", "--hard", "-q", verified_base)
        notes.write_text(notes.read_text(encoding="utf-8") + "\nWeakened exception.\n", encoding="utf-8")
        self.commit("edit verified note body")
        plan, _ = make_plan(self.repo, verified_base, "HEAD", self.policy)
        self.assertEqual(plan["tier"], "critical")
        self.assertTrue(any("changed verified-unit note:" in r.get("scope", "") for r in plan["reasons"]))

        # 5. Deleting a unit is critical.
        self.git("reset", "--hard", "-q", self.base)
        units.write_text(units.read_text(encoding="utf-8") + "| orders/extra | M1 | todo | pending | orders-retry | - |\n", encoding="utf-8")
        two_unit_base = self.commit("base with two units")
        units.write_text(
            "\n".join(line for line in units.read_text(encoding="utf-8").splitlines() if "orders/extra" not in line) + "\n",
            encoding="utf-8",
        )
        self.commit("delete unit")
        plan, _ = make_plan(self.repo, two_unit_base, "HEAD", self.policy)
        self.assertEqual(plan["tier"], "critical")
        self.assertTrue(any("removed" in r.get("scope", "") for r in plan["reasons"]))

    def test_trigger_only_and_check_swap_and_non_junit_verification(self):
        policy_data = json.loads(self.policy.read_text(encoding="utf-8"))
        policy_data["checks"].append(
            {
                "id": "lint-cmd",
                "tier": "routine",
                "kind": "command",
                "argv": ["python3", "-c", "print('ok')"],
                "timeout_s": 10,
            }
        )
        policy_data["checks"].append(
            {
                "id": "boundary-check",
                "tier": "critical",
                "kind": "junit",
                "argv": ["python3", "-B", "tests/check_orders.py", "{report}"],
                "timeout_s": 10,
                "min_tests": 2,
                "trigger_only": True,
            }
        )
        policy_data["rules"].append({"pattern": "app/auth/**", "tier": "critical", "checks": ["boundary-check"]})
        (self.repo / "policy.json").write_text(json.dumps(policy_data, indent=2) + "\n", encoding="utf-8")
        self.policy.write_text(json.dumps(policy_data, indent=2) + "\n", encoding="utf-8")
        base = self.commit("policy with trigger_only and command check")

        # Unrelated routine change must not select trigger_only check.
        (self.repo / "README.md").write_text("# Routine\n", encoding="utf-8")
        self.commit("routine edit")
        plan, _ = make_plan(self.repo, base, "HEAD", self.policy)
        self.assertEqual(plan["tier"], "routine")
        self.assertNotIn("boundary-check", plan["checks"])

        # Matching path rule selects trigger_only check and escalates to critical.
        self.git("reset", "--hard", "-q", base)
        auth = self.repo / "app/auth/session.py"
        auth.parent.mkdir(parents=True, exist_ok=True)
        auth.write_text("TOKEN = 1\n", encoding="utf-8")
        self.commit("touch auth path")
        plan, _ = make_plan(self.repo, base, "HEAD", self.policy)
        self.assertEqual(plan["tier"], "critical")
        self.assertIn("boundary-check", plan["checks"])

        # Swapping a unit's check ID to a command check and marking verified is rejected.
        self.git("reset", "--hard", "-q", base)
        units = self.repo / "work/units/orders.md"
        units.write_text(
            units.read_text(encoding="utf-8").replace(
                "partial | Retry with same key creates a duplicate order | orders-retry",
                "verified | - | PASS lint-cmd: ran command",
            ),
            encoding="utf-8",
        )
        self.commit("verify with command check")
        with self.assertRaisesRegex(ValueError, "requires junit check"):
            make_plan(self.repo, base, "HEAD", self.policy)

        # Swapping an open unit's check ID escalates to critical.
        self.git("reset", "--hard", "-q", base)
        units.write_text(
            units.read_text(encoding="utf-8").replace("orders-retry", "boundary-check"),
            encoding="utf-8",
        )
        self.commit("swap unit check id")
        plan, _ = make_plan(self.repo, base, "HEAD", self.policy)
        self.assertEqual(plan["tier"], "critical")
        self.assertTrue(any("changed unit check" in r.get("scope", "") for r in plan["reasons"]))

    def test_custom_policy_path_protected(self):
        custom = self.repo / ".factory/policy.json"
        custom.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(self.policy, custom)
        (self.repo / "policy.json").unlink()
        base = self.commit("move policy to .factory/policy.json")

        data = json.loads(custom.read_text(encoding="utf-8"))
        data["routine_paths"].append("README.md")
        custom.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        self.commit("edit custom policy")
        plan, _ = make_plan(self.repo, base, "HEAD", self.policy, policy_relpath=".factory/policy.json")
        self.assertEqual(plan["tier"], "critical")
        self.assertEqual(plan["policy_path"], ".factory/policy.json")

    def test_false_pass_claim_executes_and_fails(self):
        units = self.repo / "work/units/orders.md"
        units.write_text(
            units.read_text(encoding="utf-8").replace(
                "partial | Retry with same key creates a duplicate order | orders-retry",
                "verified | - | PASS orders-retry: claimed pass",
            ),
            encoding="utf-8",
        )
        self.commit("false pass")
        plan, catalog = make_plan(self.repo, self.base, "HEAD", self.policy)
        self.assertEqual(plan["tier"], "elevated")
        self.assertIn("orders-retry", plan["checks"])
        manifest = run_checks(self.repo, plan, catalog, self.root / "evidence")
        self.assertFalse(manifest["passed"])
        self.assertFalse(manifest["results"][0]["passed"])

    def test_dirty_checkout_and_inside_evidence_dir_rejected(self):
        plan, catalog = make_plan(self.repo, self.base, "HEAD", self.policy)
        with self.assertRaisesRegex(ValueError, "outside candidate"):
            run_checks(self.repo, plan, catalog, self.repo / "evidence")

        (self.repo / "untracked.txt").write_text("dirty\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "checkout must be clean"):
            run_checks(self.repo, plan, catalog, self.root / "evidence")

    def test_check_mutating_checkout_fails(self):
        policy_data = json.loads(self.policy.read_text(encoding="utf-8"))
        policy_data["checks"].append(
            {
                "id": "mutator",
                "tier": "routine",
                "kind": "command",
                "argv": ["python3", "-c", "open('dirty.txt', 'w').write('x')"],
                "timeout_s": 10,
            }
        )
        (self.repo / "policy.json").write_text(json.dumps(policy_data), encoding="utf-8")
        self.policy.write_text(json.dumps(policy_data), encoding="utf-8")
        new_base = self.commit("policy with mutator")
        plan, catalog = make_plan(self.repo, new_base, new_base, self.policy)
        manifest = run_checks(self.repo, plan, catalog, self.root / "evidence-mutator")
        self.assertFalse(manifest["passed"])
        self.assertIn("modified candidate checkout", manifest["results"][0]["error"])

    def test_git_symlink_in_work_rejected(self):
        os.symlink("../README.md", self.repo / "work/link.md")
        self.commit("commit symlink in work")
        with self.assertRaisesRegex(ValueError, "non-regular file"):
            self.plan()

    def test_cli_subcommands(self):
        gate_py = str(ROOT / "adapters/gate.py")
        ledger_proc = subprocess.run(
            [sys.executable, "-B", gate_py, "ledger", str(self.repo / "work")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(ledger_proc.returncode, 0, ledger_proc.stderr)

        plan_proc = subprocess.run(
            [
                sys.executable,
                "-B",
                gate_py,
                "plan",
                "--repo",
                str(self.repo),
                "--base",
                self.base,
                "--head",
                "HEAD",
                "--trusted-policy",
                str(self.policy),
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(plan_proc.returncode, 0, plan_proc.stderr)
        payload = json.loads(plan_proc.stdout)
        self.assertEqual(payload["tier"], "routine")


if __name__ == "__main__":
    unittest.main()

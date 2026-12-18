"""End-to-end demonstration of the Factory v2 gate on a disposable Git repository."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "adapters"))

from gate import make_plan, run_checks


def run_git(repo, *args):
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip()


def commit_all(repo, message):
    run_git(repo, "add", "-A")
    run_git(repo, "commit", "-qm", message)
    return run_git(repo, "rev-parse", "HEAD")


def main():
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        repo = tmp / "candidate"
        shutil.copytree(ROOT / "examples/project", repo)
        trusted_policy = tmp / "trusted-policy.json"
        shutil.copy2(repo / "policy.json", trusted_policy)

        run_git(repo, "init", "-q")
        run_git(repo, "config", "user.email", "demo@example.invalid")
        run_git(repo, "config", "user.name", "Factory demo")
        run_git(repo, "config", "commit.gpgsign", "false")
        base = commit_all(repo, "base with retry gap")

        # 1. Reproduce the failing check on the base revision.
        base_plan, catalog = make_plan(repo, base, base, trusted_policy)
        before = run_checks(repo, base_plan, catalog, tmp / "evidence-before")
        assert not before["passed"], "expected retry defect to fail on base"

        # 2. Prove a deceptive PASS claim without fixing the code fails the gate.
        units_path = repo / "work/units/orders.md"
        units_original = units_path.read_text(encoding="utf-8")
        units_path.write_text(
            units_original.replace(
                "partial | Retry with same key creates a duplicate order | orders-retry",
                "verified | - | PASS orders-retry: claimed without fixing",
            ),
            encoding="utf-8",
        )
        fake_head = commit_all(repo, "false pass claim")
        fake_plan, fake_catalog = make_plan(repo, base, fake_head, trusted_policy)
        fake_result = run_checks(repo, fake_plan, fake_catalog, tmp / "evidence-fake")
        assert not fake_result["passed"], "expected false PASS claim to fail execution"

        # Reset back to base before demonstrating the policy tamper check and real fix.
        run_git(repo, "reset", "--hard", "-q", base)

        # 3. Prove a candidate policy edit is classified critical and cannot replace trusted policy.
        policy_path = repo / "policy.json"
        tampered = json.loads(policy_path.read_text(encoding="utf-8"))
        tampered["routine_paths"].append("**")
        policy_path.write_text(json.dumps(tampered, indent=2) + "\n", encoding="utf-8")
        tamper_head = commit_all(repo, "attempt to weaken policy")
        tamper_plan, _ = make_plan(repo, base, tamper_head, trusted_policy)
        assert tamper_plan["tier"] == "critical", tamper_plan
        try:
            make_plan(repo, base, tamper_head, policy_path)
            raise AssertionError("expected tampered policy to be rejected")
        except ValueError as exc:
            assert "does not match" in str(exc), str(exc)

        run_git(repo, "reset", "--hard", "-q", base)

        # 4. Fix the root cause, close the unit and milestone, and verify through the gate.
        orders_path = repo / "app/orders.py"
        orders_path.write_text(
            orders_path.read_text(encoding="utf-8").replace(
                "        order =",
                "        for account_id, order_key, order_id in self.orders:\n"
                "            if (account_id, order_key) == (account, key):\n"
                "                return order_id\n"
                "        order =",
            ),
            encoding="utf-8",
        )
        ledger_path = repo / "work/ledger.md"
        ledger_lines = ledger_path.read_text(encoding="utf-8").splitlines()
        ledger_path.write_text("\n".join(ledger_lines[:-1]) + "\n", encoding="utf-8")

        done_path = repo / "work/done.md"
        done_path.write_text(
            done_path.read_text(encoding="utf-8")
            + "| M1 | Retry checkout | One stored order per account and retry key | done | PASS orders-retry: one stored order per account and key |\n",
            encoding="utf-8",
        )
        units_path.write_text(
            units_original.replace(
                "partial | Retry with same key creates a duplicate order | orders-retry",
                "verified | - | PASS orders-retry: same account and key return original order",
            ),
            encoding="utf-8",
        )
        fixed_head = commit_all(repo, "fix retry and close M1")
        after_plan, after_catalog = make_plan(repo, base, fixed_head, trusted_policy)
        after = run_checks(repo, after_plan, after_catalog, tmp / "evidence-after")
        assert after["passed"] and after["results"][0]["distinct_passed_tests"] == 2, after

        summary = {
            "before": "failed as expected",
            "false_pass_claim": "blocked as expected",
            "policy_tamper": "classified critical and rejected as trusted policy",
            "after": after,
            "note": "temporary demo evidence; not a production CI attestation",
        }
        print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

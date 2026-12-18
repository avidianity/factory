import os
import shutil
import tempfile
import unittest
from pathlib import Path

from ledger import check, parse_notes


ROOT = Path(__file__).resolve().parent.parent


class LedgerTests(unittest.TestCase):
    def test_empty_and_populated_ledgers(self):
        check(ROOT / "templates/work")
        check(ROOT / "examples/work")
        check(ROOT / "examples/project/work")
        check(ROOT / "work")

    def test_close_and_reopen(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "work"
            shutil.copytree(ROOT / "templates/work", work)
            ledger = work / "ledger.md"
            done = work / "done.md"
            units = work / "units/product.md"
            opened = ledger.read_text(encoding="utf-8")
            closed = done.read_text(encoding="utf-8")
            header = units.read_text(encoding="utf-8")
            milestone = "| M1 | Retry checkout | One order | active | retry-twice |\n"
            gap = "| orders/retry | M1 | partial | duplicate | retry-same-key | - |\n"

            ledger.write_text(opened + milestone, encoding="utf-8")
            units.write_text(header + gap, encoding="utf-8")
            check(work)

            ledger.write_text(opened, encoding="utf-8")
            done.write_text(
                closed + "| M1 | Retry checkout | One order | done | PASS retry-twice: one stored order |\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "unresolved units"):
                check(work)
            units.write_text(
                header + "| orders/retry | M1 | verified | - | PASS retry-same-key: one stored order | - |\n",
                encoding="utf-8",
            )
            check(work)

            units.write_text(header + gap, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "unresolved units"):
                check(work)
            done.write_text(closed, encoding="utf-8")
            ledger.write_text(opened + milestone, encoding="utf-8")
            check(work)

    def test_inconsistent_ledgers(self):
        cases = [
            ("ledger.md", "M2", "M1", "duplicate milestone"),
            ("ledger.md", "active", "done", "check status"),
            ("done.md", "done", "active", "check status"),
            (
                "done.md",
                "PASS checkout-lost-response: one receipt and one stored order",
                "FAIL checkout-lost-response: failed",
                "passing check",
            ),
            ("units/exports.md", "M2", "M3", "unknown milestone"),
            ("units/exports.md", "M2", "M1", "unresolved units"),
            ("units/exports.md", "exports/filter", "orders/retry", "duplicate unit"),
            ("units/exports.md", "#24 account switch keeps stale rows", "-", "needs a gap"),
            ("units/exports.md", "export-two-accounts", "Export Two", "pending check"),
            ("units/exports.md", "partial", "started", "unknown unit status"),
            ("units/exports.md", "N2", "-", "needs a note"),
            ("units/exports.md", "N3", "N7", "unknown note"),
            ("units/orders.md", "verified | -", "verified | retry fails", "no gaps"),
            ("units/orders.md", "PASS retry-same-key: one stored order after retry", "-", "passing check"),
            (
                "units/orders.md",
                "PASS retry-same-key: one stored order after retry",
                "PASS retry-same-key",
                "passing check",
            ),
            (
                "units/orders.md",
                "PASS retry-same-key: one stored order after retry",
                "PASS retry-same-key:",
                "passing check",
            ),
            ("units/orders.md", "retry-same-key", "retry|same-key", "expected 6 cells"),
            ("units/orders.md", "Gaps", "Notes", "expected columns"),
            ("notes.md", "N3", "N2", "duplicate note"),
        ]
        for filename, old, new, error in cases:
            with self.subTest(filename=filename, change=old), tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp) / "work"
                shutil.copytree(ROOT / "examples/work", work)
                path = work / filename
                data = path.read_text(encoding="utf-8")
                self.assertIn(old, data)
                path.write_text(data.replace(old, new, 1), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, error):
                    check(work)

    def test_missing_unit_table_leaves_empty_milestone(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "work"
            shutil.copytree(ROOT / "examples/work", work)
            (work / "units/orders.md").unlink()
            with self.assertRaisesRegex(ValueError, "M1: milestone has no units"):
                check(work)

    def test_nested_unit_can_block_closure(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "work"
            shutil.copytree(ROOT / "examples/work", work)
            area = work / "units/checkout"
            area.mkdir()
            path = area / "retries.md"
            header = (ROOT / "templates/work/units/product.md").read_text(encoding="utf-8")
            path.write_text(
                header + "| checkout/offline | M1 | partial | duplicate | retry-offline | - |\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "M1: done needs"):
                check(work)
            path.write_text(
                header + "| checkout/offline | M1 | verified | - | PASS retry-offline: one order | - |\n",
                encoding="utf-8",
            )
            check(work)

    def test_sample_heading_cannot_authorize_exclusion(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "work"
            shutil.copytree(ROOT / "examples/work", work)
            path = work / "notes.md"
            notes = path.read_text(encoding="utf-8")
            for fence in ("```", "~~~~"):
                with self.subTest(fence=fence):
                    sample = f"{fence}text\n## N2 Example\nSample decision\n{fence}\n"
                    path.write_text(notes + sample, encoding="utf-8")
                    check(work)
                    path.write_text(notes.replace("## N2 ", "## N4 ") + sample, encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, "unknown note N2"):
                        check(work)

    def test_empty_note_and_unclosed_fence_rejected(self):
        with self.assertRaisesRegex(ValueError, "empty note N1"):
            parse_notes("# Notes\n\n## N1 Empty\n\n## N2 Filled\nBody.\n")
        with self.assertRaisesRegex(ValueError, "unclosed code fence"):
            parse_notes("# Notes\n\n```text\n## N1 Trapped\nBody.\n")

    def test_symlink_in_ledger_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "work"
            shutil.copytree(ROOT / "templates/work", work)
            outside = Path(tmp) / "outside.md"
            outside.write_text("# Notes\n", encoding="utf-8")
            notes = work / "notes.md"
            notes.unlink()
            os.symlink(outside, notes)
            with self.assertRaisesRegex(ValueError, "symlinks are not allowed"):
                check(work)


if __name__ == "__main__":
    unittest.main()

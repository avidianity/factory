# Recipes

## Start a task

1. Find the relevant unit in `work/units/` and its milestone in `work/ledger.md` or `work/done.md`.
   Follow the note ID in `work/notes.md` and any linked issue.
   Search by unit, symbol, or issue ID as the ledger grows.
2. Identify the reference.
   Use the owner's accepted examples, contract, or pinned upstream implementation and tests.
   Ask about unresolved product choices before encoding them in tests.
3. Read the matching rows in the [guide index](README.md) and inspect the code and tests they name.
   Check for an existing helper and for native framework conventions before designing a new one.
4. State the smallest registered check that can expose the difference.
   Run the relevant baseline and record existing failures.
   For a bug, reproduce the failure end to end with safe data before editing.
   If reproduction fails, report the attempts and keep the gap open.
5. For new behavior, add a milestone with an observable outcome and a whole-workflow check.
   Split it only where a part has its own failure mode and check.
   Reuse an existing row for work on the same unit.
   Routine maintenance with no behavior change needs only the relevant checks.

## Close a gap

1. Describe the expected result, actual result, and where they differ.
   Include the issue ID if one exists.
   Record newly discovered gaps in the same change, including any you cannot fix.
2. Choose the matching action.

   | Finding | Action |
   | --- | --- |
   | Behavior differs | Write a regression test at the failing boundary. Observe the intended failure before fixing it. |
   | Report appears stale | Reproduce the original conditions. Remove the gap only if a named check proves the behavior already matches. |
   | Platform prevents a match | Record the observed limitation and affected users. Keep it open until the owner accepts a specific difference. |
   | Proof is missing | Restore the check or environment. Leave the unit unverified until it runs. |

3. Make the smallest complete change.
   Run the focused check again, then related tests and the real workflow where affected.
   Confirm the intended tests actually ran.
   A nonzero exit, zero selected tests, a skipped required test, a flaky result, or a stale build cannot establish a pass.
4. Update the row with the fix.
   Remove only the gap the new evidence resolves.
   For an accepted difference, cite the owner's note and test the revised expectation.
   If another gap remains, keep the unit `partial`.
5. Run the ledger, documentation, and trusted policy-selected checks.
   Reconcile linked issues with the result.
   Report mismatches if you cannot update the tracker.

## Prove the result

Test through the boundary that owns the outcome.
For user-visible work, exercise the real entry point on an isolated build with known data and role.
Check what the user sees and the authoritative effect, including failures, denials, and retries.
A screenshot alone cannot establish that a payment ran once.
Verify keyboard operation, focus, loading, empty, error, and recovery states when relevant.

For a port or replacement, pin the reference revision and cite the upstream path and symbol.
Run the same inputs against both versions.
Compare outputs, persisted state, appearance, interactions, and upstream tests.
Keep upstream clean and maintain any patch separately.
When the reference changes, reopen affected claims and rerun their checks.

For frequently executed code, use the same build settings, machine, workload, and sample method before and after.
Keep blocking I/O and full data scans off the interaction path.
Preserve full behavior when improving a benchmark.
Record latency, memory, raw sample location, and any regression against the project's budget.
For unsafe operations, name the safety assumption beside the operation and test the boundary.

When a mistake repeats, find the invariant that would prevent it.
Prefer a safer interface or constraint, then a static check, test, or runtime assertion.
Prove it rejects a broken case and accepts a valid one.
Keep prose instructions only for the judgment that remains.

## Keep the ledger consistent

Start each milestone or unit file with a title and a blank line.
Use one Markdown table per file and one physical line per row.
Use IDs such as `M1` and `N1` with positive integers and no leading zeros.
Keep the supplied column names and order.
Use `-` for an absent gap, check, or note.
Write `&#124;` for a literal pipe inside a cell.
Use plain IDs without formatting.

- `work/ledger.md` holds `open`, `active`, `blocked`, or `later` milestones.
  Give each a unique ID such as `M1`, a user outcome, a precise completion condition, and a lowercase check ID such as `orders-retry`.
  State the blocker or reason for postponement in the unit gaps or a linked note.
- `work/units/<area>.md` holds one row per unit.
  Give each a stable, unique name such as `orders/retry` and one milestone ID.
  Keep unit rows in place after closure.
  Group by area as needed, including subfolders under `work/units/`.
  Keep every Markdown file in that tree a unit table.
- `work/notes.md` records decisions, tradeoffs, measurements, and traps.
  Reference a heading like `## N1 Retry window` with `N1` in the Note cell.
  Write the heading and explanation outside fenced code blocks.
  Include who decided, why, and the exact scope of any accepted difference.
- `work/done.md` holds only `done` milestones.
  Move the row here in the closing change after every unit resolves and the whole-workflow check passes.
  Record every passing Check cell as `PASS <check-id>: <observed result>`, for example `PASS orders-retry: one stored order after retry`.
  Use this format for both verified units and done milestones.
  A passing row is a record of observed proof, never merge authority on its own.
  The trusted gate selects and runs the registered JUnit check for newly verified units and newly closed milestones.
  A regression reopens the milestone and affected units in the same change.

| Unit status | Gaps | Check | Note |
| --- | --- | --- | --- |
| `todo` | What remains to build or prove | Registered check ID | Optional |
| `partial` | Each unresolved difference or missing proof | Narrowest registered check ID | Optional |
| `verified` | `-` | `PASS <check-id>: <observed result>` | Required for an accepted difference |
| `removed` | `-` | `-` | Decision excluding the whole unit |
| `n/a` | `-` | `-` | Why the unit has no counterpart |

Every milestone must have at least one unit.
Only `verified`, `removed`, and `n/a` resolve a unit.
At least one unit must be verified before the milestone can close.
Keep exclusions out of verified totals.
Removing rows, changing milestone acceptance criteria, changing check IDs, or adding exclusions requires critical review under [policy](policy.md).
If the owner cancels an entire milestone, archive its rows together in the decision note and remove them from the tables under owner approval.
Never count canceled work as delivered.

## Deliver

Inspect the combined diff, related tests, and required checks on the merge candidate.
Verify links and cited symbols after renames.
Update derived coverage, public documentation, and release claims from the same evidence.
Keep benchmark results with the measured build and conditions.

Report the outcome, tested revision, risk tier, commands, selected tests, failure before the fix, result afterward, remaining gaps, regressions, and required approvals.
Keep raw evidence in access-controlled CI artifacts and redact sensitive details.
Follow [delivery policy](policy.md) and publish or merge only within the owner's authorization.
Clean up the resources this run created.

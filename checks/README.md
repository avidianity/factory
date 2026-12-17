# Project checks

Use the project's existing tools where possible.
A check should identify the broken rule and the record or command that needs fixing.
Run checks on disposable failing and passing inputs before relying on them.

## Ledger

The [reference validator](../adapters/ledger.py) reads the Markdown tables and note headings described in [the recipes](../templates/docs/recipes.md#keep-the-ledger-consistent).
It uses the Python standard library.
From the Factory root, run these examples.

```sh
python3 adapters/ledger.py templates/work
python3 adapters/ledger.py examples/work
python3 -B adapters/test_ledger.py
```

For a project with Python, copy the validator to `tools/ledger.py` and run `python3 tools/ledger.py work` from its root.
Otherwise implement the same checks in the project's stack.
Keep the check separate from application tests.
Run it when records or the checker change, locally and in CI where available.

Each table file contains a title, a blank line, the exact header and separator from the template, then data rows.
The checker reads all Markdown tables under `units/`, including those in subfolders.
It ignores fenced code samples when looking up note headings and explanations.
Use `M1`, `M2` and so on for milestones and `N1`, `N2` and so on for notes.
Start check cells for verified units and done milestones with `PASS` followed by the check name and result.
The checker exits unsuccessfully on the first contradiction.
It never executes commands from a row.

| Reject | Accept |
| --- | --- |
| Duplicate milestone, unit, or note | Unique IDs across open and closed files and all areas |
| Missing milestone, note, or unit table | Empty starter tables or each milestone with at least one unit |
| Verified unit with a gap or absent check | Verified unit with a named passing check and no gap |
| Unfinished unit without a gap or planned check | Partial unit that names both |
| Exclusion with no note | Removed or inapplicable unit with a decision or reason |
| Closed milestone with unfinished units or no verified unit | Closed milestone with verified work and documented exclusions |

A consistent ledger can still contain incorrect claims.
Review decisions, compare linked issue states, and run the named tests independently.
Inspect changes to scope and exclusions against the previous revision.
Derive published counts from unit rows, counting each unit once.
Report exclusions separately.

## Proof and references

- Run a known test by its exact filter and confirm the runner reports that test.
  Repeat with a nonexistent filter and require failure.
  If the runner silently succeeds, check its selected test count in a wrapper.
- Break a local link, then a cited symbol in a temporary copy.
  Confirm each check fails and passes after repair.
  Use the project's index or parser for symbol lookups.
  Record manual checks where the tool cannot resolve a reference.
- For new policy checks, keep the policy and checker on the trusted base revision.
  Treat proposed changes as untrusted data.
  See [delivery protections](../methods/delivery.md).

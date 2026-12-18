# Notes

## N1 Factory v1 scope

The owner chose the ledger, recipes, and proof rules as the default workflow for M1.
Specialist guidance remains optional.
[Design](../DESIGN.md) records how Factory adapts the reference workflow.
Existing projects keep their local decisions and protections through [Upgrade](../UPGRADE.md).

## N2 Evidence format

The first M1 checker accepted a failed test description as evidence for a verified unit.
A passing claim now starts with `PASS` and names the check.
The checker validates the record.
Reviewers still need the underlying run.

## N3 Factory v2 trusted gate and risk tiers

Factory v2 keeps v1's compact ledger and progressive disclosure while adding deterministic risk tiers (`routine`, `elevated`, `critical`), trusted base policy verification, and executable test-report validation in [gate.py](../adapters/gate.py).
Unknown paths default to `elevated`, and edits to policy, CI, tests, agent rules, or ledger scope escalate to `critical`.
Entry rules in [rules.md](../templates/rules.md) stay under an 8,000-byte budget.

## N4 Check-ID format and segment-aware globs

Passing Check cells use `PASS <check-id>: <observed result>` and pending Check cells use a lowercase check ID matching `[a-z][a-z0-9_-]*` so ledger rows map unambiguously to registered checks in `policy.json`.
`adapters/gate.py` compiles POSIX globs with segment-aware `*` and recursive `**` instead of `fnmatch`, preventing accidental cross-directory matches such as `docs/*.md` matching nested subdirectories.

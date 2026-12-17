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

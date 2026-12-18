# Kit units

| Unit | Milestone | Status | Gaps | Check | Note |
| --- | --- | --- | --- | --- | --- |
| kit/templates | M1 | verified | - | PASS test_empty_and_populated_ledgers: accepts starter, example, and kit ledgers | N1 |
| kit/closure | M1 | verified | - | PASS test_close_and_reopen: rejects an unresolved unit on a closed milestone | N1 |
| kit/evidence | M1 | verified | - | PASS test_inconsistent_ledgers: rejects failed, malformed, and missing results | N2 |
| kit/areas | M1 | verified | - | PASS test_nested_unit_can_block_closure: catches unresolved work in subfolders | - |
| kit/decisions | M1 | verified | - | PASS test_sample_heading_cannot_authorize_exclusion: ignores fenced examples | - |
| kit/gate | M2 | verified | - | PASS test_gate: validates globs, policy schema, JUnit reports, risk tiers, and anti-bypass rules | N3 |
| kit/policy | M2 | verified | - | PASS test_template_and_example_policies_valid: validates starter and example policies | N4 |
| kit/demo | M2 | verified | - | PASS verify_demo: proves base failure, false-pass rejection, policy-tamper rejection, and clean fix | N3 |
| kit/entry-budget | M2 | verified | - | PASS entry_rules_budget: templates/rules.md stays under 8000 bytes | N3 |

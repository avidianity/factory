# Project guides

Read every matching row before editing.
Start with [recipes](recipes.md) for shared steps, [delivery policy](policy.md) for risk tiers and CI, and [architecture](../ARCHITECTURE.md) for boundaries.

## Change touches

Include the paths for testing, security, SQL, performance, parallel work, unsafe operations, and release work where applicable.

| Path or trigger | Read | What it protects |
| --- | --- | --- |
| {Area path or condition} | {Guide and heading} | {Invariant or constraint} |

## Reuse before adding

| Need | Existing path and symbol | Limits |
| --- | --- | --- |
| {Operation} | {Path and symbol} | {Conditions for safe reuse} |

## Run checks

| Purpose | Command from the project root | Expected signal |
| --- | --- | --- |
| Baseline | `{command}` | {Expected result} |
| Focused test | `{command with a real filter}` | {Test name and count} |
| Workflow | `{command or steps}` | {Visible and stored result} |
| Ledger | `{command}` | {Ledger consistent or first contradiction} |
| Gate plan | `{command}` | {Risk tier, review requirement, selected checks} |
| Gate run | `{command}` | {Manifest with executed test counts} |
| Documentation | `{command}` | {References checked} |

{List prerequisites, test data, isolation limits, and cleanup steps.}
{State who reviews routine, elevated, and critical changes, which CI checks block merge, and who may publish.}
{Name the issue tracker, triage labels, and project-specific review or release steps when used.}

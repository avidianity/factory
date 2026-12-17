# Delivery protections

Use this guide when a project needs enforceable review or automated merges.
Preserve the owner's existing approval boundaries.
The ability to push a branch grants no right to approve or merge it.

## Pick the control by risk

- For routine changes, run focused checks and inspect the combined result before merge.
- For changes to shared contracts, dependencies, or background work, check callers, failure recovery, and compatibility.
- Protect authentication, isolation, billing, secrets, schema, production access, acceptance tests, CI, and review policy with owner approval.
- For destructive changes, require explicit scope, a recovery rehearsal, a stop condition, and an authorized operator.

If the project automates risk classification, use changed paths, affected callers, and diff signals from trusted policy.
Choose the highest applicable risk.
Treat unknown shared dependencies conservatively.
Never let the author set the final classification.

## Protect the checks

Run policy checks and load policy from the protected base revision.
Read proposed changes as untrusted data.
Run proposed application code and dependency installs in an isolated job without privileged credentials.
Require independent ownership approval for changes to workflows, check scripts, policy, agent rules, and their enforcement.
Prevent agent credentials from approving protected changes or bypassing required checks.

For first activation, land the policy under owner review, then configure required checks with authorization.
Test a proposed change that disables a check and confirm the trusted check still blocks it.
Confirm an ordinary valid change passes.
Keep local hooks fast and repeat critical checks in CI.

## Review the revision that would land

Read the original request, ledger units, reference, and diff.
Check for dropped assertions, skipped tests, weaker fixtures, hidden suppressions, and unapproved scope changes.
Run relevant checks against the combined tree, including migrations and shared record IDs.
Refresh the evidence after changes to the branch or its base.
A failing, missing, pending, or stale required check blocks merge.

Report user impact, verification commands and results, residual risk, and recovery steps.
Include the precise decision needed from the owner.
After an authorized merge, verify the resulting revision and report any discrepancy.

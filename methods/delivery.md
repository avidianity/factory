# Delivery protections

Use this guide alongside [delivery policy](../templates/docs/policy.md) when configuring enforceable review, risk tiers, or automated CI gates.
Preserve the owner's existing approval boundaries.
The ability to push a branch grants no right to approve or merge it.

## Pick the control by risk

- For `routine` changes on allowlisted low-impact paths, run fast baseline checks and standard project review.
- For `elevated` changes to application code, shared contracts, dependencies, newly verified ledger claims, or unknown paths, run affected regression and integration checks and require independent review.
- Protect authentication, authorization, tenancy, billing, secrets, schema, migrations, production access, test oracles, check scripts, `policy.json`, CI workflows, agent rules, and scope exclusions as `critical` with independent owner approval.
- For destructive changes, require explicit scope, a recovery rehearsal, a stop condition, and an authorized operator.

Automate classification from the trusted base using [gate.py](../adapters/gate.py) or a native equivalent.
Choose the highest applicable risk across changed paths, ledger scope changes, affected callers, and diff signals.
Treat unknown paths and shared dependencies conservatively.
Never let the author set or downgrade the final classification.

## Protect the checks

Run `gate.py plan` and load `policy.json` from the protected base revision, reading candidate Git objects strictly as data.
Run `gate.py run`, application tests, and dependency installs on the clean combined merge candidate inside an ephemeral, unprivileged worker without privileged credentials.
Never execute untrusted candidate code inside a privileged `pull_request_target` workflow.
Require independent ownership approval for changes to workflows, check scripts, `policy.json`, agent rules, test oracles, and branch protection.
Prevent agent credentials from approving protected changes or bypassing required checks.

For first activation, land `policy.json` and the gate under owner review, then configure required status checks and branch protection with explicit authorization.
Test a proposed change that disables a check, weakens policy, skips a required test, or fabricates a `PASS` claim and confirm the trusted gate blocks it.
Confirm an ordinary valid change passes.
Keep local hooks fast and repeat required checks in CI.

## Review the revision that would land

Read the original request, ledger units, reference, and combined diff.
Check for dropped assertions, skipped tests, weaker fixtures, hidden suppressions, and unapproved scope changes.
Run required checks against the combined merge candidate, including migrations and shared record IDs.
Refresh evidence after changes to the branch or its base.
A failing, missing, pending, or stale required check blocks merge.

Report user impact, risk tier, verification commands and observed results, residual risk, and recovery steps.
Include the precise decision needed from the owner.
After an authorized merge, verify the resulting revision and report any discrepancy.

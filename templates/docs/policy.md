# Delivery and risk policy

## Baseline controls

Every project enforces these controls by default.
Keep any stricter local control unless the owner approves a documented change with a replacement and review date.

- Protected CI policy and independent ownership approval, with no author self-approval.
- Secret scanning across proposed changes.
- Reproducible dependency installation using locked versions and pinned toolchains.
- Native linting, type checking, and build checks where applicable.
- Ledger validation, nonempty test selection, and test-oracle protection.
- Verification against the exact combined merge candidate.

Local hooks are convenience only, never merge authority.
A failed, missing, stale, or pending required check blocks delivery.

## Risk tiers

| Tier | Trigger | Required proof and approval |
| --- | --- | --- |
| `routine` | Allowlisted low-impact paths with no elevated or scope signal | Baseline and focused checks; standard project review. |
| `elevated` | Application code, shared dependencies, contracts, newly verified claims, or unknown paths | Affected regression and integration tests; independent review. |
| `critical` | Auth, authorization, tenancy, billing, secrets, schema, migrations, destructive actions, tests, checks, policy, CI, agent rules, or scope exclusions | Elevated gates plus boundary or recovery proof, independent owner approval, and rollback or forward-fix plan. |

Risk is the highest tier across trusted path rules, ledger scope changes, affected callers, and diff signals.
Unknown paths default to `elevated`.
The author cannot downgrade risk.
Policy edits must land on a separately reviewed revision before later changes rely on new check IDs.

## Trusted CI installation

1. Keep the gate script, `policy.json`, check catalog, `CODEOWNERS`, and workflow files on the protected default branch.
   Require independent owner approval for changes to them, test oracles, and agent rules.
   Pin third-party CI actions and build dependencies to reviewed immutable revisions.
   Require up-to-date merge candidates or a merge queue.
2. Run classification in a read-only job from the protected base checkout.
   Inspect the base and candidate commits strictly as Git data without executing candidate code.
   Verify the trusted `policy.json` matches the base commit byte-for-byte.
3. Run the selected checks on a clean checkout of the exact combined merge candidate inside an ephemeral, unprivileged worker.
   Give that worker no production credentials, minimal token scope, isolated test databases, and an evidence directory outside the repository.
   Never run candidate code inside a privileged `pull_request_target` workflow.
4. Publish job exit status through the CI platform as required status checks.
   Enforce independent and owner approvals through branch protection and ownership rules.
   Treat evidence manifests and logs as diagnostic artifacts rather than cryptographic attestations, keep them access-controlled, and redact secrets.
   Because candidate code can forge test output if it alters test files, oracle and check changes always require independent owner review.
5. Prove the controls before marking them active.
   Verify that a failing test, zero selected tests, a policy tamper, a stale candidate, and an unapproved scope exclusion fail to pass silently.
   Confirm an ordinary valid change passes and lands cleanly.

## Check economics

Prefer native framework linters, compilers, and affected-test runners over custom wrappers.
Cache dependencies by trusted lockfiles and isolate caches between untrusted and protected branches.
Track p50 and p95 feedback time alongside escaped defects.
Start with a 10-second target for local fast checks and 5 minutes for routine CI, adjusting to real workload data.
Split slow security scans and recovery rehearsals by trigger or schedule without dropping required merge or release gates.
Give every exception an owner, reason, and expiry date.

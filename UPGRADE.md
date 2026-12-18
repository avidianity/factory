# Upgrade to Factory v2

Keep product code, accepted decisions, and active protections intact.
An upgrade changes project guidance, policy wiring, and checks.
It grants no new permission to merge, change branch protection, or publish.

## Find both revisions

Read the Factory revision in the project's rules source.
For v0, start with `.rules` and follow its entry links.
Identify the owner-requested target or the exact v2 revision supplying this playbook.
If they match, report that the project is current and stop.
If the source is unknown, reconstruct it from project history or ask before replacing anything.
For first adoption, use [Bootstrap](BOOTSTRAP.md).

Compare the two Factory revisions and the project's local edits.
Read the [survey](BOOTSTRAP.md#1-survey-without-writing) and check for active work, local overrides, installed skills, CI jobs, and checks tied to old paths.
Preserve stricter controls and decisions even when the new kit omits them.

## Map a v1 project

| Existing v1 content | v2 treatment |
| --- | --- |
| `AGENTS.md` (or rules source) | Keep local boundaries and revision history. Add routes to `docs/policy.md` and `policy.json`, keeping the entry file under 8,000 bytes. |
| `work/ledger.md`, `work/done.md`, `work/units/*.md` | Preserve all milestone IDs, unit rows, and history. Update passing Check cells to `PASS <check-id>: <observed result>` and pending cells to lowercase registered check IDs. |
| `work/notes.md` | Preserve all note IDs and decisions intact. |
| `docs/recipes.md` and `docs/README.md` | Merge v2 ledger check-ID rules and gate commands (`plan` and `run`) while preserving local commands and helpers. |
| `tools/ledger.py` (if installed) | Update `tools/ledger.py` and add `tools/gate.py` plus `policy.json` from the v2 templates. |
| Existing CI workflows | Add the two-phase trusted gate jobs (read-only base classification and unprivileged candidate execution) alongside existing checks. |

## Map a v0 project

The [v0.10.0 kit](https://github.com/avidianity/factory/tree/v0.10.0) remains the reference for its original workflows.
Use the project's own recorded version when comparing changes.

| Existing v0 content | v2 treatment |
| --- | --- |
| `.rules` and agent links | Keep the source and links. Merge the compact v2 entry rules and point to actual local paths. |
| `MAP.md`, domain guides, and glossaries | Index useful boundaries, terms, and helpers where they live. Avoid a second copy. |
| Accepted decisions and standing permissions | Link the original decisions from `work/notes.md`. Preserve scope, expiry, and approval requirements. |
| Specs, tickets, dependencies, and tracker labels | Map active user outcomes to milestones and independently checkable parts to units. Keep issue IDs and dependencies. |
| Feature maps, verification contracts, and evidence | Link each unit to its narrowest registered check in `policy.json`. Keep runtime steps and historical evidence. |
| Deferred tests, corrections, known failures | Record affected gaps. A closed ticket alone cannot verify a unit. |
| Review modes, risk tiers, ownership, hooks, and CI | Map existing path rules and checks into `policy.json` and `docs/policy.md`. Removing a default from Factory never disables a local control. |
| Owner guide, skills, locks, and tool settings | Preserve installed versions and working commands. Keep local entry instructions for every retained skill. |
| Code quality, SQL, and multi-agent policies | Keep active analyzers such as native linters or `codeint` with regression ratchets, and route to guides only from matching tasks. |

For example, if a v0 project requires owner review for migrations and enforces a 300-line file-size ratchet, keep both in `policy.json`, CI, and the local guide during upgrade.

## Plan and apply

1. Classify each change as add, merge, retain, retire, or wording only.
   Identify stale links, renamed paths, check-ID migrations, and local modifications.
   Preserve all milestone and note IDs, unit history, and evidence.
2. Show one plan listing old and new paths, conflicts, policy and check changes, and rollback steps.
   Ask about each unresolved decision separately.
   Require explicit approval for retiring any existing rule, skill, check, or file.
   Get plan approval before editing.
3. On an isolated branch, capture baseline check results and durations.
   Follow [Fit the files](BOOTSTRAP.md#3-fit-the-files) for approved changes only.
   Migrate active work first, link historical records in place, and keep old paths usable until every consumer moves.
   Land `policy.json` and gate updates on the protected base under independent review before enforcing them on feature branches.
4. Rerun every retained protection and prove new checks both ways.
   Compare open issues, unit counts, exclusions, and accepted differences before and after.
   Test a previously forbidden change, a policy tamper, and a deceptive pass claim in disposable copies and confirm they fail.
   If any protection regresses, restore it before continuing.
5. Complete [setup verification](BOOTSTRAP.md#4-prove-setup), including a question about each changed rule.
   Update the recorded revision and date only when the agreed migration passes.
   Check the final diff and rerun affected checks.
   On a blocker, leave the previous revision recorded and report incomplete steps.
6. [Hand over](BOOTSTRAP.md#5-hand-over) the result with retained controls, intentional removals, missing proof, and the next request.
   To roll back, reverse only the upgrade changes and verify the previous entry routes and checks.
   Preserve unrelated edits and any new work records.

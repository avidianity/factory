# Upgrade to Factory v1

Keep product code, accepted decisions, and active protections intact.
An upgrade changes project guidance and its checks.
It grants no new permission to merge or publish.

## Find both revisions

Read the Factory revision in the project's rules source.
For v0, start with `.rules` and follow its entry links.
Identify the owner-requested target or the exact v1 revision supplying this playbook.
If they match, report that the project is current and stop.
If the source is unknown, reconstruct it from project history or ask before replacing anything.
For first adoption, use [Bootstrap](BOOTSTRAP.md).

Compare the two Factory revisions and the project's local edits.
Read the [survey](BOOTSTRAP.md#1-survey-without-writing) and check for active work, local overrides, installed skills, and checks tied to old paths.
Preserve stricter controls and decisions even when the new kit omits them.

## Map a v0 project

The [v0.10.0 kit](https://github.com/avidianity/factory/tree/v0.10.0) remains the reference for its original workflows.
Use the project's own recorded version when comparing changes.

| Existing project content | v1 treatment |
| --- | --- |
| `.rules` and agent links | Keep the source and links. Merge the short entry rules and point to actual local paths. |
| `MAP.md`, domain guides and glossaries | Index useful boundaries, terms and helpers where they live. Avoid a second copy. |
| Accepted decisions and standing permissions | Link the original decisions from notes. Preserve scope, expiry and approval requirements. |
| Specs, tickets, dependencies and tracker labels | Map an active user outcome to a milestone and its independently checkable parts to units. Keep issue IDs and dependencies. |
| Feature maps, verification contracts and evidence | Link each unit to its narrowest real check. Keep runtime steps and historical evidence. |
| Deferred tests, corrections, known failures | Record affected gaps. A closed ticket alone cannot verify a unit. |
| Review modes, risk tiers, ownership, hooks and CI | Keep enforcement and its instructions together. Removing a default from Factory never disables a project control. |
| Owner guide, skills, locks and tool settings | Preserve installed versions and working commands. Keep local entry instructions for every retained skill. |
| SQL, operational and multi-agent policies | Route to those guides only from relevant tasks. Retain existing safety boundaries. |

For example, a project may require owner review for migrations.
Keep that rule, its protected check, and its guide even if the new rules template contains no migration section.

## Plan and apply

1. Classify each change as add, merge, retain, retire, or wording only.
   Identify stale links, renamed paths, and local modifications.
   For a later v1 upgrade, preserve all milestone and note IDs, unit history, and evidence.
2. Show one plan listing old and new paths, conflicts, check changes, and rollback steps.
   Ask about each unresolved decision separately.
   Require explicit approval for retiring any existing rule, skill, check, or file.
   Get plan approval before editing.
3. On an isolated branch, capture baseline results.
   Follow [Fit the files](BOOTSTRAP.md#3-fit-the-files) for approved changes only.
   Migrate active work first.
   Link historical records in place.
   Keep old paths usable until every consumer moves.
4. Rerun retained checks and prove new checks both ways.
   Compare open issues, unit counts, exclusions, and accepted differences before and after.
   Test a previously forbidden change in a disposable copy and confirm the protection still rejects it.
   If a protection breaks, restore it before continuing.
5. Complete [setup verification](BOOTSTRAP.md#4-prove-setup), including a question about each changed rule.
   Update the recorded revision and date only when the agreed migration passes.
   Check the final diff and rerun affected checks.
   On a blocker, leave the previous revision recorded and report incomplete steps.
6. [Hand over](BOOTSTRAP.md#5-hand-over) the result with retained v0 policies, intentional removals, missing proof, and the next request.
   To roll back, reverse only the upgrade changes and verify the previous entry routes and checks.
   Preserve unrelated edits and any new work records.

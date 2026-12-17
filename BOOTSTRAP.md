# Bootstrap a project

Use this playbook for a new project or one adopting Factory for the first time.
If the project already records a Factory revision, use [Upgrade](UPGRADE.md).
Work from a single Factory revision throughout.
Record its exact tag or commit, including when the default branch is ahead of the latest release.

## 1. Survey without writing

Read the project's current instructions, decisions, and documentation index first.
Inspect manifests, lockfiles, scripts, test paths, and CI definitions.
Find the existing rules source, agent entry files, tracker, active work, review policy, and protected paths.
Identify generated and reference trees, public artifacts, secrets boundaries, and production restrictions.

Trace one real user workflow through the code and tests.
Find its entry point, authoritative state, reusable helpers, known failures, and smallest relevant check.
For a port, identify the exact reference revision, source paths, and tests.
For a new product, use the owner's accepted example.

Ask only for missing decisions, one per message.
Start with the first outcome and what would prove it.
Give a recommendation and explain the consequence.
If a project is empty, do not invent a stack, commands, modules, or a product backlog.

## 2. Agree on the plan

Map [the project files](templates/README.md) to the project's existing homes.
Show the owner the planned additions, merges, checks, first milestone, and any unresolved decisions.
Name what stays untouched.

- Keep existing rules, tools, test paths, and review protections.
  Merge into an existing index or rules source.
  Preserve links from every agent entry point.
- Use native framework conventions where they govern layout, data access, migrations, or tests.
  Record the boundary once and omit conflicting advice.
  Ask about remaining conflicts individually.
- Prefer the project's own tools for [ledger and documentation checks](checks/README.md).
  Use the supplied validator only where its runtime and table format fit.
- Consult [specialist guides](methods/README.md) only for relevant risks.
  Do not install skills, configure remote services, or add approval tiers by default.

Get approval of the plan before editing the project.
Approval covers only the listed work.
Keep publication, external tracker edits, and changes to protected settings within explicit authorization.

## 3. Fit the files

Work in an isolated branch under project rules.
Run existing relevant checks and record baseline failures before editing.
Preserve local changes and stop any operation that would overwrite them.

1. Fit [rules](templates/rules.md) to the established agent entry point.
   Record the Factory revision and date.
   Keep one source under 8,000 bytes for new setups.
   Route to detail instead of loading every guide at startup.
2. Fill the [guide index](templates/docs/README.md) with real paths, symbols, and commands.
   Keep the [recipes](templates/docs/recipes.md) consistent with the actual file layout.
   Run commands in a safe environment before documenting them as working.
   If a command is missing, name the missing capability and the next check to build.
3. Add [architecture](templates/ARCHITECTURE.md) for the first real boundary.
   Merge the [glossary](templates/GLOSSARY.md) with the project's vocabulary.
   Omit sections without facts and remove their routes.
4. Set up open work, closed work, unit tables, and notes from the [templates](templates/README.md).
   Use [the example](examples/README.md) for format only.
   Start with the agreed outcome and units, linked to existing issues and decisions.
   Mark work verified only after the named check passes.
   Leave the tables empty if no outcome has been agreed.
5. Implement the checks in the plan and prove both failing and passing cases in disposable copies.
   Record their commands in the guide index.
   If the project has no tooling yet, run the reference check outside the project or perform the checks manually.
   Record missing automation as open work in the handoff.
   Never claim a check runs in CI before observing it there.

## 4. Prove setup

Start from the project entry point with no Factory documents or conversation history as context.
Walk through the first task using the files alone.

- Can a reader locate the unit, reference, owner decision, and helper before editing?
- Which command detects the gap, and what happens if it selects zero tests?
- How does the reader prove the workflow and close or reopen the milestone?
- Which changes need approval, and which files and environments must stay untouched?

Check every answer against the project.
Fix missing routes, broken links, unresolved template fields, and commands that do not work as described.
Run the ledger and documentation checks and compare failures with the baseline.
Review the diff for accidental changes to product code, local policy, credentials, or generated files.

## 5. Hand over

Report the installed revision, changed files, proof, open gaps, and remaining approvals.
Distinguish local checks from active CI protections.
Give one exact next request using the project's first real milestone.
For example, `Prove M1 through checkout and report any remaining gaps.`
If no milestone exists, use `Plan the first user workflow and show me what counts as done.`

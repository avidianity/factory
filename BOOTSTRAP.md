# Bootstrap a project

Use this playbook for a new project or one adopting Factory for the first time.
If the project already records a Factory revision, use [Upgrade](UPGRADE.md).
Work from a single Factory revision throughout.
Record its exact tag or commit, including when the default branch is ahead of the latest release.

## 1. Survey without writing

Read the project's current instructions, decisions, and documentation index first.
Inspect manifests, lockfiles, scripts, test paths, CI workflows, approval boundaries, and recent check durations.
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
Classify each existing control to retain, strengthen, replace, or retire.
Show the owner the planned additions, merges, path risk rules, check catalog, approval boundaries, first milestone, and any unresolved decisions.
Name what stays untouched.

- Keep existing rules, tools, test paths, and review protections.
  Merge into an existing index or rules source and preserve links from every agent entry point.
- Use native framework conventions where they govern layout, data access, migrations, or tests.
  Record the boundary once and omit conflicting advice.
- Prefer native linters, compilers, migration engines, and test runners before adding custom scripts.
  Use the supplied [ledger validator](adapters/ledger.py) and [gate](adapters/gate.py) where Python fits, or implement equivalent controls in the project's stack.
- Consult [specialist guides](methods/README.md) only for relevant risks.
  Do not install third-party skills or configure remote services without explicit approval.

Get approval of the plan before editing the project.
Approval covers only the listed work.
Keep publication, external tracker edits, branch protection settings, and production access within explicit authorization.

## 3. Fit the files

Work in an isolated branch under project rules.
Run existing relevant checks and record baseline failures and timings before editing.
Preserve local changes and stop any operation that would overwrite them.

1. Fit [rules](templates/rules.md) to the established agent entry point.
   Record the Factory revision and date.
   Keep one entry source under 8,000 bytes and route to detail instead of loading every guide at startup.
2. Fill the [guide index](templates/docs/README.md) with real paths, symbols, and commands.
   Install [recipes](templates/docs/recipes.md) and [delivery policy](templates/docs/policy.md) consistent with the actual file layout.
   Run commands in a safe environment before documenting them as working.
   If a command is missing, name the missing capability and the next check to build.
3. Add [architecture](templates/ARCHITECTURE.md) for the first real boundary and merge the [glossary](templates/GLOSSARY.md) with the project's vocabulary.
   Omit sections without facts and remove their routes.
4. Set up open work, closed work, unit tables, and notes from the [templates](templates/README.md).
   Use [the example](examples/README.md) for format only.
   Start with the agreed outcome and units, linked to existing issues and decisions.
   Mark work verified only after the named check passes.
   Leave the tables empty if no outcome has been agreed.
5. Configure `policy.json` from [templates/policy.json](templates/policy.json) with real path rules, baseline checks, and JUnit or native test checks.
   Do not add a check unless it has an owner, a real failure it detects, a valid passing example, a command, and a feedback budget.
   Prove failing and passing cases in disposable copies.
   Land `policy.json` and the gate on the protected base revision under independent review, and configure CI per [delivery policy](templates/docs/policy.md#trusted-ci-installation).
   Never claim a check runs in CI before observing it there.

## 4. Prove setup

Start from the project entry point with no Factory documents or conversation history as context.
Walk through the first task using the project files alone.

- Can a fresh agent locate the unit, reference, owner decision, helper, and risk policy before editing?
- Which command detects the gap, and what happens if it selects zero tests or skips a required case?
- How does the agent prove the workflow, run the trusted gate, and close or reopen the milestone?
- Do missing evidence, a failed check, a policy tamper, a scope exclusion, and an unknown path trigger the intended risk tier and failure?
- Which changes need independent or owner approval, and which files and environments must stay untouched?

Check every answer against the project.
Fix missing routes, broken links, unresolved template fields, and commands that do not work as described.
Run the ledger, gate, and documentation checks against the exact merge candidate and compare failures with the baseline.
Review the diff for accidental changes to product code, local policy, credentials, or generated files.

## 5. Hand over

Report the installed revision, changed files, actual check results, baseline comparison, retained controls, open gaps, rollback steps, and remaining approvals.
Distinguish local runs from active CI protections.
Give one exact next request using the project's first real milestone.
For example, `Prove M1 through checkout and report any remaining gaps.`
If no milestone exists, use `Plan the first user workflow and show me what counts as done.`

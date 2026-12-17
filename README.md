# Factory v1.0.0

Factory gives coding agents a way to finish one user workflow and prove it works.
A **ledger** tracks what remains open and which check proves each part.
The next agent can start from that record without reading the previous conversation.

## Start

Give a coding agent this request in a new or existing project.

```text
Bootstrap this project from https://github.com/avidianity/factory.
Read BOOTSTRAP.md at the same revision and follow it.
```

If the project already uses Factory, use [Upgrade](UPGRADE.md) instead.

```text
Upgrade this project to Factory v1 from https://github.com/avidianity/factory.
Read UPGRADE.md there and preserve our local decisions and checks.
```

Both playbooks survey the project before writing and ask for approval of the plan.
Neither requires a particular language, issue tracker, agent, or skill installer.
To use a local checkout, replace the repository URL with its path.

## What changes in v1

[Bootstrap](BOOTSTRAP.md) starts with one real task.
The [rules](templates/rules.md) point to the relevant code, decisions, and [recipes](templates/docs/recipes.md).
The agent names a check before editing, reproduces the failure, and runs the same check after the change.
The agent updates the ledger in the same change.

For example, a retry after a timeout can create two orders even when both requests return success.
The [worked example](examples/README.md) follows that bug from a report through a regression test to a closed milestone.

After setup, try one of these requests.

```text
Plan checkout as one milestone. Show me what counts as done.
Fix the duplicate order on retry. Show me the failing check and the passing run.
What still blocks checkout? Use the ledger and flag any missing evidence.
```

The v0 review tiers, check catalog, and third-party skills no longer come with every setup.
[Specialist guidance](methods/README.md) stays available for projects that need it.
[Upgrade](UPGRADE.md) keeps existing protections until the owner explicitly changes them.

## Where to look

| Question | Start here |
| --- | --- |
| What goes into a project? | [Project files](templates/README.md) |
| What do the terms mean? | [Glossary](GLOSSARY.md) |
| How do I know a milestone is done? | [Ledger rules](templates/docs/recipes.md#keep-the-ledger-consistent) |
| Can CI check those records? | [Ledger check](checks/README.md) |
| Can I start a playbook as a skill? | [Optional skills](skills/README.md) |
| Where do these rules come from? | [Design and sources](DESIGN.md) |
| How do I change Factory itself? | [Contributor instructions](AGENTS.md) |

John Michael Manlupig · [MIT license](LICENSE)

# Working on Factory

Factory supplies project instructions, worked examples, and a reference ledger checker.
Keep the default workflow independent of the project's language, tracker, and coding agent.

## Start here

Read the owner's request, then the relevant [unit](work/units/kit.md), [milestone](work/ledger.md), and [note](work/notes.md).
Search [closed work](work/done.md) before creating a duplicate.
Use the [recipes](templates/docs/recipes.md) for changes to kit behavior.
Name the check before editing and reproduce reported failures through the documented entry point.

| Change | Read first | Verify |
| --- | --- | --- |
| Setup or migration | [Bootstrap](BOOTSTRAP.md), [Upgrade](UPGRADE.md), [file mapping](templates/README.md) | Assemble the project files outside Factory and follow their links |
| Rules and reference behavior | [Design](DESIGN.md), [glossary](GLOSSARY.md), [rules](templates/rules.md) | Check the first task and closing recipe from the project's entry file |
| Ledger format | [Check contract](checks/README.md), [worked example](examples/README.md) | Update the template, example, checker, and tests together |
| Specialist advice or optional skills | [Methods](methods/README.md), [skills](skills/README.md) | Verify entry paths and keep optional tools out of default setup |

Keep local facts in the project that owns them.
Reuse `adapters/ledger.py` and its `check` function for ledger validation.
Keep project templates self-contained after installation.
Write one sentence per source line and cite paths and symbols.
Never change a user's checkout, push, tag, or publish as part of a documentation check.

## Before handoff

Run these commands from the Factory root with the tools installed.

```sh
python3 adapters/ledger.py work
python3 adapters/ledger.py templates/work
python3 adapters/ledger.py examples/work
python3 -B adapters/test_ledger.py
markdownlint-cli2 "**/*.md"
lychee --config lychee.toml "./**/*.md"
actionlint
```

Check the page limits and denied words in [the workflow](.github/workflows/docs.yml).
Report unavailable checks, any remaining gaps, and the exact results.
Clean up temporary projects and fixtures.

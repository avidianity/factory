# Working on Factory

Factory supplies project instructions, a trusted policy and evidence gate, worked examples, and specialist guides.
Keep the default workflow independent of the project's language, tracker, and coding agent.

## Start here

Read the owner's request, then the relevant [unit](work/units/kit.md), [milestone](work/ledger.md), and [note](work/notes.md).
Search [closed work](work/done.md) before creating a duplicate.
Use the [recipes](templates/docs/recipes.md) and [delivery policy](templates/docs/policy.md) for changes to kit behavior.
Name the check before editing and reproduce reported failures through the documented entry point.

| Change | Read first | Verify |
| --- | --- | --- |
| Setup or migration | [Bootstrap](BOOTSTRAP.md), [Upgrade](UPGRADE.md), [file mapping](templates/README.md) | Assemble the project files outside Factory and follow their links |
| Rules, policy, and reference behavior | [Design](DESIGN.md), [glossary](GLOSSARY.md), [rules](templates/rules.md), [policy](templates/docs/policy.md) | Check entry-file size, first task, risk routing, and closing recipe |
| Ledger or gate logic | [Checks and gate](checks/README.md), [worked example](examples/README.md), [ledger.py](adapters/ledger.py), [gate.py](adapters/gate.py) | Update template, example, checker, gate, demo, and tests together |
| Specialist advice or optional skills | [Methods](methods/README.md), [skills](skills/README.md) | Verify entry paths and keep optional tools out of default setup |

Keep local facts in the project that owns them.
Reuse `adapters/ledger.py` inside `adapters/gate.py` so ledger parsing has one authoritative home.
Keep project templates self-contained after installation and keep `templates/rules.md` under 8,000 bytes.
Write one sentence per source line and cite paths and symbols.
Never change a user's checkout, push, tag, or publish as part of a documentation check.

## Before handoff

Run these commands from the Factory root with the tools installed.

```sh
python3 -B adapters/ledger.py work
python3 -B adapters/ledger.py templates/work
python3 -B adapters/ledger.py examples/work
python3 -B adapters/ledger.py examples/project/work
python3 -B adapters/gate.py ledger work
python3 -B adapters/gate.py ledger templates/work
python3 -B adapters/gate.py ledger examples/work
python3 -B adapters/gate.py ledger examples/project/work
python3 -B adapters/test_ledger.py
python3 -B adapters/test_gate.py
python3 -B examples/verify_demo.py
markdownlint-cli2 "**/*.md"
lychee --config lychee.toml "./**/*.md"
actionlint
```

Check the page limits, entry-rules size budget, and denied words in [the workflow](.github/workflows/docs.yml).
Report unavailable checks, any remaining gaps, and the exact results.
Clean up temporary projects and fixtures.

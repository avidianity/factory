# Factory v2.0.0

Factory gives coding agents a fast, auditable loop to finish one user workflow and prove it works under trusted policy.
A **ledger** tracks open work and required checks so the next session resumes without conversation history.
A **trusted gate** classifies risk from the protected base, executes newly claimed checks, and verifies real test reports.

## Start

Give a coding agent this request in a new or existing project.

```text
Bootstrap this project from https://github.com/avidianity/factory.
Read BOOTSTRAP.md at the same revision and follow it.
```

If the project already uses Factory v0 or v1, use [Upgrade](UPGRADE.md) instead.

```text
Upgrade this project to Factory v2 from https://github.com/avidianity/factory.
Read UPGRADE.md there and preserve our local decisions and checks.
```

Both playbooks survey the project before writing and ask for approval of the plan.
Neither requires a particular language, issue tracker, agent, or skill installer.
To use a local checkout, replace the repository URL with its path.

## What changes in v2

Factory v2 unites v1's lightweight ledger and progressive disclosure with v0's strongest security and governance protections.
Enforce more through trusted tooling and instruct less through prose.

- **Lightweight entry rules:** [rules](templates/rules.md) stay compact and route agents to the exact guide each task needs.
- **Deterministic risk tiers:** [delivery policy](templates/docs/policy.md) and [policy.json](templates/policy.json) classify changes as `routine`, `elevated`, or `critical` from the trusted base.
- **Verified evidence, not self-attestation:** [gate.py](adapters/gate.py) validates ledger consistency, detects scope or oracle changes, runs newly claimed checks, and checks JUnit test counts and required cases.
- **Protected CI and anti-bypass controls:** unknown paths default to `elevated`, author edits cannot downgrade risk, and policy, CI, test, and exclusion changes require `critical` owner review.
- **Native engineering hygiene:** projects keep native framework conventions and adopt ratcheted quality controls where tools are reliable.

Run the reference checks and end-to-end demo from the Factory root using Python 3.10+ and Git with no external Python packages.

```sh
python3 -B adapters/ledger.py work
python3 -B adapters/gate.py ledger examples/project/work
python3 -B adapters/test_ledger.py
python3 -B adapters/test_gate.py
python3 -B examples/verify_demo.py
```

The [worked example](examples/README.md) demonstrates a duplicate-order retry bug, blocks a deceptive pass claim and a policy tamper, and passes after the real fix.

## Where to look

| Question | Start here |
| --- | --- |
| What goes into a project? | [Project files](templates/README.md) |
| What do the terms mean? | [Glossary](GLOSSARY.md) |
| How do risk tiers and trusted CI work? | [Delivery policy](templates/docs/policy.md) |
| How do I keep the ledger consistent? | [Ledger rules](templates/docs/recipes.md#keep-the-ledger-consistent) |
| How do the checks and gate work? | [Checks and gate](checks/README.md) |
| Where is specialist engineering and security guidance? | [Specialist guidance](methods/README.md) |
| Can I start a playbook as a skill? | [Optional skills](skills/README.md) |
| Where do these rules come from? | [Design and sources](DESIGN.md) |
| How do I change Factory itself? | [Contributor instructions](AGENTS.md) |

John Michael Manlupig · [MIT license](LICENSE)

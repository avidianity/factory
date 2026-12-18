# Why Factory works this way

Factory v2 follows one core principle: enforce more through trusted tooling, instruct less through prose.
Version 0 proved that strict governance, risk tiers, and security gates prevent sloppy regressions, but always-loaded policies slowed routine work and consumed context.
Version 1 cut ceremony with a persistent ledger and short task recipes inspired by Artur Rok's [RSCode](https://github.com/rokartur/rscode), but left risk classification, oracle protection, and proof execution as prose conventions.
Version 2 keeps v1's short loop and restores v0's strongest protections inside a small trusted gate and compact policy.

## What carries over

| Source | Factory v2 rule |
| --- | --- |
| [RSCode instructions](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/AGENTS.md) | Keep entry rules short, protect other sessions and reference trees, and route each edit to its evidence. |
| [RSCode ledger](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/port/ledger.md) and [glossary](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/GLOSSARY.md) | Track one row per unit, separate open and closed work, and make scope decisions explicit. |
| [RSCode recipes](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/docs/recipes.md) and [index](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/docs/README.md) | Find the unit, decision, reusable helper, and failing check before editing; route by affected area. |
| [Factory v0.10.0](https://github.com/avidianity/factory/tree/v0.10.0) | Derive deterministic risk tiers from trusted base policy, protect test oracles and CI, and enforce baseline security and code quality with native tools. |

## What the ledger and gate buy

A ticket or an agent summary can claim that retry works while a second request still charges a customer twice.
A table checker alone verifies that rows are well formed, not that the named test actually ran on the merge candidate.
In Factory v2, newly verified units and newly closed milestones must name a registered JUnit check in `policy.json`.
[gate.py](adapters/gate.py) verifies the trusted policy against the protected base commit, classifies changed paths and ledger edits without trusting author labels, runs the selected checks on a clean candidate checkout, and checks that required test cases actually executed and passed.
Historical verified rows are not replayed unnecessarily on unrelated changes, keeping routine feedback fast.

The ledger owns scope and evidence.
The policy owns risk tiers and executable check selection.
The tracker holds discussion and assignment.
Notes preserve decisions, measurements, and traps.
Architecture explains boundaries, and the guide index routes each task to the exact files and commands it needs.

## Honest boundaries and targets

The reference gate is a local and CI proof runner, not a remote approval service or sandbox.
It performs path and ledger risk analysis, not semantic source analysis or dependency graph traversal.
Native security scanning, migration testing, branch protection, ownership enforcement, and isolated CI workers must be configured and observed on the project's platform.
Because candidate code can still forge test output if it edits test files, oracle and check edits are classified `critical` and require independent owner approval.

Factory v2 targets high velocity, navigability, maintainability, governance, security, and autonomous resume together:

- **Entry rules stay under 8 KiB** with progressive disclosure to task-specific guides.
- **No silent downgrade:** unknown paths default to `elevated`, and scope, policy, CI, and test changes escalate to `critical`.
- **No self-verified claims:** newly verified units and closed milestones trigger real check execution and nonempty test-report verification.
- **Native tooling first:** projects use their own compilers, linters, migration tools, and analyzers instead of brittle custom regex checks.

When a mistake repeats, change the interface, constraint, or check that let it through.
Add prose only for judgment that still needs a person.

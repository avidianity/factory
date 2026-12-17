# Why Factory works this way

[RSCode](https://github.com/rokartur/rscode) has a precise target.
It can run a reference editor, inspect the matching source, and port the tests.
An ordinary product often starts from a decision about what a user should be able to do.
Factory uses that decision and a reproducible example as the reference when no upstream product exists.

## What carries over

| RSCode source | Factory rule |
| --- | --- |
| [Agent instructions](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/AGENTS.md) | Keep instructions short, protect other sessions and reference trees, and route each edit to its evidence. |
| [Ledger](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/port/ledger.md) and [glossary](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/GLOSSARY.md) | Track one row per unit, separate open and closed work, and make scope decisions explicit. |
| [Recipes](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/docs/recipes.md) | Find the unit, decision, source, reusable code, and failing check before editing. |
| [Documentation index](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/docs/README.md) | Route by affected area and list helpers by path and symbol. |
| [Performance](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/docs/performance.md) | Measure the same workload before and after changing a hot path. |
| [Memory safety](https://github.com/rokartur/rscode/blob/878794e4958ee7c19f5e6ea857ee63599b9b8d4f/docs/memory-safety.md) | Document the assumption behind each unsafe operation and check its boundary. |

These are original, stack-independent instructions inspired by Artur Rok's RSCode workflow.
The editor's infrastructure, release channels, performance targets, and platform exclusions belong to that product.

## What the records buy

A ticket can say that retry works while a second request still charges a customer twice.
The unit row must name a check that distinguishes those outcomes.
A milestone also needs a check through the whole workflow.
A table validator can catch missing rows and contradictory status claims.
Only running the checks establishes behavior.

The ledger owns scope and evidence.
The tracker holds discussion and assignment.
Notes preserve decisions, measurements, and traps.
Architecture explains boundaries.
An area guide explains how to change one area.
The index tells an agent which of those sources to read.

Keep existing systems that already serve those purposes.
Give each fact one home and route to it.
When a mistake repeats, change the interface, constraint, or check that let it through.
Add prose only for judgment that still needs a person.

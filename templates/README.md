# Project files

Use [Bootstrap](../BOOTSTRAP.md) to fit these files to a project.
This index stays in Factory.
Paths below are defaults.
Change all references together when the project already has a home for a fact.

| Source | Project destination | Contents |
| --- | --- | --- |
| [rules.md](rules.md) | `AGENTS.md` or the established rules source | Authority, hard boundaries, routes, execution contract, Factory revision |
| [ARCHITECTURE.md](ARCHITECTURE.md) | `ARCHITECTURE.md` | One end-to-end path, ownership, and invariants |
| [GLOSSARY.md](GLOSSARY.md) | `GLOSSARY.md` | Shared words and project terms |
| [docs/README.md](docs/README.md) | `docs/README.md` | Area guides, existing helpers, check commands |
| [docs/recipes.md](docs/recipes.md) | `docs/recipes.md` | Start work, close gaps, prove behavior, maintain ledger, deliver |
| [docs/policy.md](docs/policy.md) | `docs/policy.md` | Baseline controls, risk tiers, trusted CI, check economics |
| [policy.json](policy.json) | `policy.json` | Trusted path rules and executable check catalog |
| [work/ledger.md](work/ledger.md) | `work/ledger.md` | Open milestones |
| [work/done.md](work/done.md) | `work/done.md` | Closed milestones and workflow evidence |
| [work/units/product.md](work/units/product.md) | `work/units/<area>.md` | One row per unit, grouped by area |
| [work/notes.md](work/notes.md) | `work/notes.md` | Decisions and findings by stable ID |

For Python-capable projects, copy [ledger.py](../adapters/ledger.py) and [gate.py](../adapters/gate.py) to `tools/`.
Otherwise implement the equivalent ledger, risk-classification, and report-verification controls in the project's native stack.
Replace fields in braces with facts.
Delete unused instructions, examples, and rows.
Keep the ledger table headers even when no work exists.
Add area guides only when they answer a real question.
Use [the example](../examples/README.md) to check the shape of a populated ledger and executable gate.

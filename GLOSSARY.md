# Factory glossary

The [project glossary](templates/GLOSSARY.md) defines the words agents use in the ledger and policy.
These additional terms apply to Factory itself.

- **Owner** means the person responsible for the project's intent and approval boundaries.
- **Bootstrap** means fitting Factory to a project for the first time.
- **Upgrade** means moving a project between Factory revisions while preserving local decisions and protections.
- **Recipe** means the ordered steps for a recurring task.
- **Adapter** means a tool-specific implementation of a Factory rule, such as `adapters/ledger.py` or `adapters/gate.py`.
- **Gate** means the trusted-base verifier that checks ledger consistency, classifies risk, runs selected checks, and validates test reports.
- **Oracle** means the test assertions, fixtures, snapshots, or check scripts that decide whether behavior passes.
- **Specialist guide** means advice a project can adopt for a particular risk or workflow.

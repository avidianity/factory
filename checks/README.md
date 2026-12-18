# Project checks and gate

Use the project's existing native tools where possible.
Every automated check needs a trusted implementation, a failing example, a passing example, an owner, a trigger, and a feedback budget.
Enforce each invariant at the lowest layer that can decide it.

## Baseline catalog

Configure applicable baseline controls once and add earned optional checks as real failure modes appear.

| Control | Trigger | Reference or native implementation |
| --- | --- | --- |
| Ledger integrity and new proof selection | Every change | [ledger.py](../adapters/ledger.py) and [gate.py](../adapters/gate.py). |
| Trusted risk classification | Every change | [gate.py](../adapters/gate.py) path and ledger diff rules; add semantic or reverse-dependency checks when needed. |
| Secret scanning | Every change | Approved native secret scanner. |
| Trusted CI, protected checks, and review | Every change | CI platform, branch protection, `CODEOWNERS`, and merge queue. |
| Reproducible dependency installation | Dependency changes and CI | Frozen lockfile and pinned toolchain. |
| Lint, type checks, and build | Applicable code changes | Native compiler, linter, and build command. |
| Regression and nonempty test selection | Behavior changes and verified claims | Native test runner producing JUnit XML verified by [gate.py](../adapters/gate.py). |
| Test-oracle integrity | Test, fixture, or checker edits | `critical` classification and independent owner review. |
| Tenant, auth, and billing boundaries | Critical domain changes | Real integration tests covering denial, cross-tenant isolation, and retries. |
| SQL migration history and upgrade | Schema or migration changes | Native migration engine, immutable history check, disposable target database. |
| Recovery rehearsal | Destructive or operational changes | Restore rehearsal and explicit owner approval. |
| File size, duplication, and dead code | When reliable tools and a baseline exist | Native analyzer or `codeint` with a regression ratchet. |
| Performance and memory | Hot-path changes | Reproducible workload compared against the project budget. |
| Documentation links and entry size | Guide or rules changes | Link checker and entry-file size budget. |

The included `gate.py` is intentionally small and does not replace CI platform enforcement, branch protection, or native security scanners.
Observe actual CI execution before claiming a control is active.

## Ledger format contract

The [reference validator](../adapters/ledger.py) checks the Markdown tables and note headings described in [the recipes](../templates/docs/recipes.md#keep-the-ledger-consistent) using only the Python standard library.
Each table file contains a `#` title heading, a blank line, the exact header and separator from the template, then data rows.
The validator reads all Markdown tables under `units/`, including subfolders, rejects symlinks, and ignores fenced code samples when parsing `notes.md`.

- Use `M1`, `M2`, and so on for milestones and `N1`, `N2`, and so on for notes.
- Use lowercase check IDs matching `[a-z][a-z0-9_-]*` in pending Check cells, such as `orders-retry`.
- Record passing Check cells for verified units and done milestones as `PASS <check-id>: <observed result>`, such as `PASS orders-retry: one stored order after retry`.
- The validator never executes commands from ledger rows.

| Reject | Accept |
| --- | --- |
| Duplicate milestone, unit, or note | Unique IDs across open and closed files and all areas |
| Missing milestone, note, or unit table | Empty starter tables or each milestone with at least one unit |
| Verified unit with a gap or invalid check cell | Verified unit with `PASS <check-id>: <result>` and `-` gaps |
| Unfinished unit without a gap or lowercase check ID | Partial or todo unit naming both |
| Exclusion with no note, or note hidden in a code fence | Removed or `n/a` unit citing a real note outside code blocks |
| Closed milestone with unfinished units or no verified unit | Closed milestone with verified work and documented exclusions |

## Reference gate

[gate.py](../adapters/gate.py) reuses [ledger.py](../adapters/ledger.py) and adds trusted-base risk classification, check selection, clean-checkout execution, and JUnit XML verification.
Requires Python 3.10+ and Git with no third-party Python dependencies.

```sh
python3 -B adapters/gate.py ledger work
python3 -B adapters/gate.py plan --repo "$CANDIDATE" --base "$BASE" \
  --head "$HEAD" --trusted-policy policy.json
python3 -B adapters/gate.py run --repo "$CANDIDATE" --base "$BASE" \
  --head "$HEAD" --trusted-policy policy.json --evidence-dir "$EVIDENCE_DIR"
```

- `plan` resolves `base` and `head`, confirms `base` is an ancestor of `head`, verifies `--trusted-policy` matches `base:policy.json` (or `--policy-path`) byte-for-byte, parses both committed ledgers, and emits the risk tier, review level, reasons, and selected checks as JSON.
- Unknown paths default to `elevated`.
  Glob patterns in `policy.json` are segment-aware (`*` matches within one path segment; `**` matches across segments).
- Deleting a milestone or unit, changing milestone acceptance criteria, changing check IDs, adding or modifying exclusions, editing a verified unit's note or note reference, or touching `policy.json` escalates to `critical`.
- Newly verified units and newly closed milestones must reference a registered `junit` check in `policy.json`, which `gate.py` selects and runs automatically.
- `run` requires a clean checkout at `head` before and after every check, writes logs, reports, and `manifest.json` to a new directory strictly outside the candidate repository, and rejects missing, empty, duplicate, skipped-required, failing, symlinked, or DTD-containing JUnit XML reports.

From the Factory root, run the full check and test suite:

```sh
python3 -B adapters/ledger.py templates/work
python3 -B adapters/ledger.py examples/work
python3 -B adapters/test_ledger.py
python3 -B adapters/test_gate.py
python3 -B examples/verify_demo.py
```

For Python-capable projects, copy `adapters/ledger.py` and `adapters/gate.py` to `tools/` and configure `policy.json` from [templates/policy.json](../templates/policy.json).
Keep `policy.json`, `tools/ledger.py`, and `tools/gate.py` on the protected default branch as described in [delivery policy](../templates/docs/policy.md#trusted-ci-installation).

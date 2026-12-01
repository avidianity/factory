# file-size

**Invariant**:
A change creates no application source file over 300 source lines, and adds no source lines to a file that is already over 300.
Source lines exclude blank lines and comments.
Test files, test fixtures, database migrations, frozen versioned schemas or public contracts, and generated files are exempt.

The budget is a Default.
The Project keeps it in the check's configuration, changes it only by an ADR, and a change to it is Tier 3; see [test-oracle-guard](./test-oracle-guard.md).
Files that were over budget before the check existed stay in a baseline; their `cleanup` issue splits them.
A change may shrink a baselined file, and must never grow it.

**Why**:
A long file almost always mixes concerns: models, state, parsing, helpers, and views end up side by side.
Readers and agents must then load and scroll past unrelated code to change one thing, and every edit risks a neighbor.
Each change that grows a long file makes the later split harder.

**Applies when**: the Project has application code.

**Runs in**: hook and CI, on the files that the change touches.

**Failing case**:
A change adds a new 420-line screen file that holds the screen, three dialogs, and a status strip.
Also failing: a change adds 40 lines to a 1,900-line controller file in the baseline.

**Passing case**:
The change adds the screen in a 180-line file and puts each dialog and the status strip in its own file under the feature's `widgets/` folder.
Also passing: before it adds the 40 lines, the change extracts the part of the 1,900-line controller it touches into its own file, so the controller shrinks.
Also passing (false-positive trap): a 600-line generated file, a 500-line test file, or a 350-line file in which 80 lines are comments and blank lines.

**Error text**:
`<file> has <n> source lines; the budget is <limit>. Split it by concern (models, state, parsing, helpers, views) into separate files, extracting the part you touch first; never raise the budget to pass.`

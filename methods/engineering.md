# Engineering boundaries

Start with the project's architecture, language conventions, and existing helpers.
Read installed versions, bundled documentation, official versioned documentation, and source before relying on an unfamiliar API.

## Keep changes local

Keep one concern per file.
Separate parsing, state, storage, and presentation when they have independent reasons to change.
Keep related files in the area that owns the behavior.
Extract the part you are changing from a mixed file before expanding it.
Verify behavior before and after the extraction.

If the project uses a size check, count application source lines with a language-aware tool.
Exclude comments, blank lines, tests, fixtures, migrations, generated files, and frozen contracts.
The v0 default was 300 source lines.
For files already over the limit, reject growth and allow reductions.
Use the existing project limit unless the owner accepts a change.

## Reuse deliberately

Search for the existing operation by behavior, type, and caller.
Extend a shared helper only when callers need the same contract and failure semantics.
Keep independent domains separate when sharing would force them to evolve together.
Record common helpers by path and symbol in the guide index.

Use the project's existing dependency mechanism.
Check license, maintenance, security, runtime costs, and lockfile changes.
Read configuration at a defined boundary and fail clearly on invalid values.
Preserve the cause of errors without exposing sensitive input.

## Make constraints visible

Explain safety assumptions and non-obvious constraints beside the code that depends on them.
Link temporary workarounds to an issue or note with a removal condition.
Delete obsolete code once no supported caller needs it.
For automated checks, use the compiler, linter, or parser and demonstrate both a real violation and a valid exception.

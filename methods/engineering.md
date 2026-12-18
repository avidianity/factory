# Engineering boundaries

Start with the project's architecture, native framework conventions, and existing helpers.
Read installed versions, bundled documentation, official versioned documentation, and source before relying on an unfamiliar API.

## Keep changes local

Keep one concern per file and one clear owner per invariant.
Separate parsing, state, storage, and presentation when they have independent reasons to change.
Keep related files in the area that owns the behavior.
Extract the part you are changing from a mixed file before expanding it, with no-behavior-change proof, without forcing unrelated refactors.

Use language-aware file-size, duplication, dead-code, and dependency checks where reliable tools exist.
Prefer the native linter, compiler, or a supported analyzer such as `codeint`, verifying supported syntax and installed versions before relying on it.
Never write brittle regex scanners for language semantics.
Exclude comments, blank lines, tests, fixtures, migrations, generated files, and frozen contracts by documented policy.
A suggested starting point for file size is 300 application source lines, not a universal law.
For files already over the limit, use a regression ratchet that rejects growth and allows reductions rather than blocking the entire legacy repository.
Keep the existing project limit unless the owner accepts a change.

## Reuse deliberately

Search for the existing operation by behavior, type, and caller.
Extend a shared helper only when callers need the same contract and failure semantics.
Keep independent domains separate when sharing would force them to evolve together.
Record common helpers by path and symbol in the guide index.

Use lockfiles, pinned toolchains, and reproducible dependency installs.
Check license, maintenance, security, transitive risk, and runtime costs before adding a package.
Do not add a dependency for a trivial operation already supported by the stack.
Read configuration at a defined boundary and fail clearly on invalid values.
Preserve the cause of errors without exposing sensitive input.

## Make constraints visible

Explain safety assumptions and non-obvious constraints beside the code that depends on them.
Link temporary workarounds to an issue or note with a removal condition.
Delete obsolete code once no supported caller needs it.
For automated checks, use the compiler, linter, or parser and demonstrate both a real violation and a valid exception.

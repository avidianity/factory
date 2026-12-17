# Runtime verification

Use a repeatable journey when a unit test cannot show the user outcome.
Keep the following steps in the area's guide and name the journey in the ledger.

1. Launch an isolated build with synthetic fixtures, a known role, and no real external effects.
   Record the revision, data version, and environment.
2. Check the build identity, health, process owner, and data scope before driving it.
   Refuse stale builds and resources owned by another run.
3. Exercise the real entry point using stable control names or public commands.
   Include the relevant loading, empty, denial, timeout, and retry paths.
4. Assert both the user-visible result and the authoritative state.
   Check that a refused operation leaves no effect.
5. Save sanitized assertions, traces, and screenshots for this revision.
   State which external boundaries use test doubles.
6. Stop only processes this run started and remove its fixtures.
   Repeat cleanup to prove it is safe and keeps the evidence intact.

## Compare with a reference

Use matching fixtures, dimensions, input sequence, locale, theme, and permissions.
Check keyboard navigation, pointer behavior, focus, accessibility, rendering, and state after restart where applicable.
Record each mismatch in the affected unit.
Keep the expected output independent of the implementation under test.

## Check the verifier

In a disposable environment, break the stored effect while leaving the screen correct.
The verifier must fail for that reason.
Restore the effect and require a clean run.
Try the wrong revision and role as separate cases.
An environment mismatch leaves the result inconclusive.
When a verifier becomes stale, distinguish a changed requirement from a regression before changing any expectation.

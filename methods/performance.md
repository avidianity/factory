# Performance and safety

## Measure the user path

Choose a representative workload and record the exact command, fixture, machine load, build settings, and revision.
Define a budget in units users experience, such as milliseconds per interaction or peak memory during import.
Compare like runs and separate cold starts from warm ones.
Keep raw samples, distribution, peak memory, and the result of the correctness check.
Repeat noisy comparisons before drawing conclusions.

Check for blocking I/O, full-tree scans, repeated per-row calls, and unbounded allocation.
Keep work proportional to the visible or changed data where possible.
Exercise large inputs and cancellation.
Report every measured regression, its magnitude, and the reason to accept or reject the tradeoff.
Keep published numbers tied to the measured release.

## Inventory unsafe boundaries

For raw memory, foreign calls, or unchecked concurrency, keep a short inventory by path and symbol.
Name the safety assumption, who guarantees it, how long it holds, and the failure mode.
Explain that assumption at the operation itself.
Prefer a safe wrapper with one owner.
Test invalid input, ownership transfer, cancellation, and teardown as applicable.

Use the project's compiler, analyzer, or runtime checks to detect new unsafe sites.
Require review of any new boundary or weakened assumption.
Prove the check catches a new unreviewed site and accepts the reviewed wrapper.

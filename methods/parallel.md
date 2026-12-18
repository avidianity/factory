# Parallel work

Use multiple workers only for authorized work with independent write scopes.
Prove a single workflow first.
More workers help only while review, test environments, and CI have capacity.

## Assign one outcome

Give each worker a milestone and unit ID, the reference, base revision, allowed write paths, dependencies, registered check ID, and stop conditions.
Include where to return results.
Assign shared contracts, ledger conflicts, and final integration to one person or session.
Split unit tables by area when unrelated edits repeatedly collide.

Each worker uses an isolated checkout and branch, synthetic test data, database or schema, ports, and evidence directory outside the repository.
Reserve shared hardware or external accounts with a lease where available.
Never modify another session's checkout.
No worker approves its own protected changes.

## Integrate

1. Confirm the reported branch and revision and inspect the actual diff.
2. Reproduce the worker's checks and resolve overlapping contracts at the owning boundary.
3. Run the trusted gate (`plan` and `run`) and workflow checks on the combined merge candidate.
   Check for duplicate milestone or note IDs, incompatible migrations, stale assumptions, and missing handoffs.
4. Return or remove only the resources this session created.
   Preserve unmerged work and report the location of any remaining changes.

Track accepted outcomes per hour, escaped defects, p95 review and CI queue time, and cost per accepted outcome.
Reduce concurrency when queue time grows faster than accepted work.
Earn higher autonomy through measured results rather than equating more sessions with throughput.
For larger operations, the [v0 fleet reference](https://github.com/avidianity/factory/tree/v0.10.0/fleet) covers assignments, capacity, and promotion policies.

# Parallel work

Use multiple workers only for authorized work with independent write scopes.
Prove a single workflow first.
More workers help only while review, test environments, and CI have capacity.

## Assign one outcome

Give each worker a milestone and unit ID, the reference, allowed paths, dependencies, named check, and stop conditions.
Include the base revision and where to return results.
Assign shared files and integration to one person or session.
Split unit tables by area when unrelated edits repeatedly collide.

Each worker uses its own checkout, branch, test data, database or schema, ports, and evidence directory.
Reserve shared hardware or external accounts for one run at a time.
Never modify another session's checkout.
Use the project's lease mechanism when available.

## Integrate

1. Confirm the reported branch and revision and inspect the actual diff.
2. Reproduce the worker's checks and resolve overlapping contracts at the owning boundary.
3. Run the workflow and ledger checks on the combined tree.
   Check for duplicate IDs, incompatible migrations, stale assumptions, and missing handoffs.
4. Return or remove only the resources this session created.
   Preserve unmerged work and report the location of any remaining changes.

Track time to an accepted outcome, escaped defects, cost, and queue time.
Reduce concurrency when the queue grows faster than accepted work.
For larger operations, the [v0 fleet reference](https://github.com/avidianity/factory/tree/v0.10.0/fleet) covers assignments, capacity, and promotion policies.

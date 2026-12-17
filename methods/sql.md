# SQL and data changes

Use the project's native migration and query tools.
Where a framework owns that lifecycle, follow its documented conventions.
Apply raw SQL guidance to the paths that actually issue SQL.
Record engine, driver, migration tool, versions, local commands, and type conventions in the area guide.

## Queries and contracts

- Bind values as parameters.
  Choose dynamic identifiers and ordering from a finite allow-list using the driver's safe facilities.
  Use syntax-aware tooling for enforcement.
- Specify cardinality, absent rows, join behavior, nullability, precision, and driver conversions.
  Distinguish instants, calendar dates, local time, and recurring schedules.
- Enforce durable invariants with keys, constraints, and appropriate isolation.
  Test queries under the actual application role with synthetic records in two tenants.
  Check joins, aggregates, exports, and denial paths.
- Run integration checks on a disposable instance of the target engine.
  Schema-derived types can establish column shape.
  Exercise live driver conversions and behavior separately.
- Bound result sizes, use stable pagination, and justify indexes with representative plans and write costs.

## Concurrency and retries

Keep all statements in a transaction on its own connection.
Choose locking, conditional updates, and conflict handling for the actual invariant.
Test concurrent writes and interrupted retries.
Bound retries around the entire transaction and guard against repeating external effects.

## Migrations and recovery

1. Establish a baseline and check for drift.
   Keep applied versioned migrations immutable and store repeatable scripts separately.
   Check identifiers and ordering on the combined branch.
2. Serialize execution and inspect state after a partial failure.
   Repair forward when rollback would lose data.
3. Prove clean creation and upgrade from every supported baseline with existing synthetic rows.
   Check constraints, data preservation, and final schema agreement.
4. For continuous availability, expand the schema, migrate data, switch consumers, then remove obsolete paths.
   Verify old and new readers and writers during rollout.
   Assess locks, table rewrites, transaction support, and deployment order.
5. For bulk changes, verify row scope and counts before execution.
   Use bounded, resumable batches and rehearse interruption and restart.
6. For destructive changes, obtain explicit approval and rehearse restoration.
   Record the data-loss window, recovery time, and last safe rollback point.
   Recreating a table does not restore its data.

Run operational rehearsals separately from application tests.
See [failure injection](failure-injection.md) for additional cases.

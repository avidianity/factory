# Example of closing a gap

This fictional order service illustrates the ledger format.
The checks and results below are examples.

A customer submits an order, loses the response, and retries.
The service returns success twice.
The order history shows two orders.

## Before the fix

The owner expects retries with the same key to return the original order.
The agent finds [N1](work/notes.md#n1-retry-window) and reads the existing order lookup.
The open milestone and unit look like this.

| ID | Outcome | Done when | Status | Check |
| --- | --- | --- | --- | --- |
| M1 | Retry checkout | A lost response leaves one order | active | checkout_lost_response |

| Unit | Milestone | Status | Gaps | Check | Note |
| --- | --- | --- | --- | --- | --- |
| orders/retry | M1 | partial | #18 creates two orders on retry | retry_same_key | N1 |

## What distinguishes a fix

The agent drops the first response after the service saves the order.
The test retries with the same account and key, then reads the stored orders.
It also checks that another account can use that key independently.

```text
Before   retry_same_key          expected 1 order, found 2
After    retry_same_key          1 order, same ID on both responses
After    retry_other_account     2 accounts, 1 order each
After    checkout_lost_response  1 receipt and 1 stored order
```

The agent removes the gap in [orders](work/units/orders.md) and moves M1 to [closed milestones](work/done.md).
The agent leaves M2 in [open milestones](work/ledger.md).
Its [export units](work/units/exports.md) still need proof.
If the retry bug returns, move M1 back and restore the gap on the same unit.
An open gap in a nested table such as `work/units/checkout/retries.md` also blocks M1.
The email exclusion in M2 depends on [N2](work/notes.md#n2-download-only).
A sample heading inside a code block cannot supply that decision.

# Example of closing a gap

This fictional order service illustrates both the Factory v2 ledger format and the executable trusted gate.

A customer submits an order, loses the response, and retries.
The service returns success twice.
The order history shows two orders.

## Before the fix

The owner expects retries with the same account and key to return the original order.
The agent finds [N1](work/notes.md#n1-retry-window) and inspects the existing order store.
The open milestone and unit look like this.

| ID | Outcome | Done when | Status | Check |
| --- | --- | --- | --- | --- |
| M1 | Retry checkout | A lost response leaves one order | active | checkout-lost-response |

| Unit | Milestone | Status | Gaps | Check | Note |
| --- | --- | --- | --- | --- | --- |
| orders/retry | M1 | partial | #18 creates two orders on retry | retry-same-key | N1 |

## What distinguishes a fix

The agent reproduces the duplicate order before editing.
The test retries with the same account and key, then checks the stored order count and returned ID.
It also checks that another account can use the same key independently.

```text
Before   orders::retry_same_key       expected 1 order, found 2
After    orders::retry_same_key       1 order, same ID on both responses
After    orders::retry_other_account  2 accounts, 1 order each
```

The agent removes the gap in [orders](work/units/orders.md), records `PASS retry-same-key: one stored order after retry`, and moves M1 to [closed milestones](work/done.md).
The agent leaves M2 in [open milestones](work/ledger.md) because its [export units](work/units/exports.md) still need proof.
If the retry bug returns, move M1 back and restore the gap on the same unit.
An open gap in a nested table such as `work/units/checkout/retries.md` also blocks M1.
The email exclusion in M2 depends on [N2](work/notes.md#n2-download-only).
A sample heading inside a code block cannot supply that decision.

## Run the executable gate demo

[verify_demo.py](verify_demo.py) runs [gate.py](../adapters/gate.py) against a disposable Git copy of [examples/project](project/policy.json) and proves four cases end to end:

1. The unfixed base repository fails `orders-retry`.
2. A commit that marks `orders/retry` as `verified` without fixing [orders.py](project/app/orders.py) triggers `orders-retry` and fails execution.
3. A commit that weakens [policy.json](project/policy.json) is classified `critical` and rejected as a trusted policy.
4. The real fix plus ledger closure passes `orders-retry`, verifies both required JUnit test cases, and writes `manifest.json` outside the repository.

```sh
python3 -B examples/verify_demo.py
```

---
id: code/batch-jobs-state-their-failure-strategy
title: A batch job states what one failed item does
kind: rule
summary: Decide and document whether a batch stops at the first failure or carries on; one that carries on lists the failed items at the end.
scope: universal
applies_to: []
tags: [silent-failures, data-loss]
params: {}
requires: []
conflicts: []
related:
  - code/errors-keep-their-cause-and-are-never-swallowed
  - database/multi-step-writes-are-atomic
enforced_by: []
status: draft
---

## Rule

For work that goes item by item (imports, queues, syncs), choose one of these and say which in the
code:

- **stop:** the first failure ends the batch;
- **continue:** each failure is logged with the item's id, the rest is done, and the job ends with a
  summary of what failed. It does not report success when items failed.

An item is either done or not done. If a later step of an item fails, undo its earlier steps, so
that the next run does not take a half-finished item for a finished one.

## Why

Without a decision, a batch does whatever its loop happens to do: it dies on item 3 of 10,000, or
finishes "successfully" with 200 items missing. A half-written item is worst, because the next run
sees that it exists and skips it.

## Seen in practice

A sync counted a record as having images as soon as one was stored. When the second insert failed,
every later run skipped the record, and its list stayed incomplete for good.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/error-handling-standards.mdc
  locator: Partial failure (batches)
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: ETL - Screenshot sync idempotency (partial failure rollback)
  origin: unknown
  backed_by: incident
```

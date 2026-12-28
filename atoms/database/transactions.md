---
number: 100
id: database/transactions
title: 'Transactions: changes that belong together succeed or fail together'
kind: rule
summary: When one action needs several writes, do them in one transaction, one database function or a cascade; never as separate calls from the client.
scope: universal
applies_to: []
tags: [consistency, data-loss, functions, atomicity]
params: {}
requires: []
conflicts: []
related:
  - code/batch-failure-strategy
enforced_by: []
status: draft
---

## Rule

When an action needs several writes that only make sense together (save a rating and update the
average, delete a record and its children), do them in one transaction, one database function or a
declared cascade. Never chain them as separate calls from the client.

A transaction cannot undo what happens outside the database, such as an e-mail or a payment. Do that after
the commit. If it must not be lost, write a row in the same transaction that says it is still to be done,
and let a job do it and mark it done.

## Why

Between two calls, the network can drop, the tab can close or the second write can be refused. The
first one stays, and the data contradicts itself until someone notices.

## Notes

Added in review (2026-12-27), not in the sources: what a transaction cannot undo.

## Further reading

- [PostgreSQL tutorial, transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html): several steps as one
  all-or-nothing operation.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/mybatis-patterns/SKILL.md#L229), in a MyBatis guide:
  "Put transaction boundaries around use cases in the service layer."
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/php.md#L37), in a review guide for PHP:
  "Missing transaction boundaries when a changed multi-step write must be atomic"

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/database-standards.mdc
  locator: Transactions
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/dos-and-donts-standards.mdc
  locator: Don't, multi-step deletes
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Atomic Multi-Step Mutations via DB RPC
  origin: unknown
  backed_by: stated
```

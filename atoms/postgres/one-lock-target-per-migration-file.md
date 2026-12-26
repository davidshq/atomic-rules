---
number: 189
id: postgres/one-lock-target-per-migration-file
title: One lock target per migration file
kind: rule
summary: A migration that alters an existing table holds only a lock timeout and that one alter; backfills, indexes and validation each go in later files.
scope: stack
applies_to: [postgres]
tags: [migrations, locks]
params:
  lock_timeout: how long an alter may wait for its lock before failing, such as 5s
requires: []
conflicts: []
related:
  - database/migrations-harden-when-another-database-runs-them
enforced_by: []
status: draft
---

## Rule

- A file that runs `ALTER TABLE`, `ALTER TYPE`, `CREATE INDEX` on an existing table, or similar starts
  with `SET lock_timeout = '{{lock_timeout}}'` and contains that one alter and nothing else: no index,
  no backfill, no function rewrite.
- Each of these gets its own later file, after the alter has committed: a data backfill, `SET NOT NULL`,
  a column comment, an index, `VALIDATE CONSTRAINT`. A backfill that disables a trigger is three files:
  disable, update, enable.
- Add foreign keys on existing tables as `NOT VALID`, then validate in the next file. Index foreign key
  columns.
- Build an index on an existing table with `CREATE INDEX CONCURRENTLY`, in a file that the migration tool
  runs outside a transaction. A plain `CREATE INDEX` blocks all writes to the table until it is done. If
  a concurrent build fails, drop the invalid index it leaves behind.
- Before `SET NOT NULL` on a large table, add `CHECK (column IS NOT NULL) NOT VALID` and validate it in a
  later file. `SET NOT NULL` then skips its scan of the table.
- Exception: a brand new table with its policies, indexes and triggers is one target and one file.
  Files that only define functions, grants or policies are not lock targets; do not invent a split.

## Why

A migration runs in one transaction, so every statement after an `ACCESS EXCLUSIVE` lock runs while
holding it, and a backfill or index build there blocks all traffic to the table.

## Seen in practice

Two incidents came from the same gap: the rule named `ALTER TABLE` only, so a file paired `ALTER TYPE`
with function rewrites, and another combined a trigger-disabled backfill with `SET NOT NULL`. Older
migrations modeled the bad pattern, which agents copied.

## Variants

The source uses a lock timeout of 5s.

## Notes

Added in review (2026-12-23), not in the source: `CREATE INDEX CONCURRENTLY`, and the check constraint
before `SET NOT NULL`.

## Further reading

- [PostgreSQL, CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html): a standard build locks out writes; a concurrent
  one does not, but cannot run in a transaction block.
- [PostgreSQL, ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html): when `NOT VALID` and a valid check constraint save
  a scan of the table.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/deprecation-and-migration/SKILL.md#L191) (part)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/sql.md#L12) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/sql-expert-review.mdc
  locator: DDL paragraph
  origin: unknown
  backed_by: incident
  date: 2026-08-26
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: sql-expert-review entry, backfill and ALTER TYPE lock split triggers
  origin: unknown
  backed_by: incident
```

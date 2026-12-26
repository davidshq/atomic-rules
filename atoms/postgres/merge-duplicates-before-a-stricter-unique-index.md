---
number: 188
id: postgres/merge-duplicates-before-a-stricter-unique-index
title: Merge duplicates before a stricter unique index
kind: rule
summary: Before a migration makes a uniqueness rule stricter, such as ignoring case, merge the rows that would now collide, with everything that refers to them.
scope: stack
applies_to: [postgres]
tags: [migrations]
params: {}
requires: []
conflicts: []
related:
  - database/classify-each-migration-before-promoting
  - postgres/one-lock-target-per-migration-file
enforced_by: []
status: draft
---

## Rule

1. Count the rows that collide under the new rule, in the production data.
2. Choose which row stays, and point every foreign key at it before you delete the others.
3. Then create the index on the new expression, such as `lower(name)`, and drop the old constraint.

## Why

The index cannot be created while two rows collide. The migration passes on a development database,
which has no such rows, and fails in production.

## Notes

Counting first and moving the foreign keys were added in extraction. To pick one row per group by
UUID, use `(array_agg(id ORDER BY id))[1]`: `min()` does not accept a UUID in Postgres 16 or 18
(tested).

## Further reading

- [PostgreSQL, CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html): `UNIQUE` checks the rows that are already there
  when the index is created.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Dedup Before Creating Case-Insensitive Unique Indexes; min(uuid) Not Available — Use array_agg Instead
  origin: unknown
  backed_by: incident
```

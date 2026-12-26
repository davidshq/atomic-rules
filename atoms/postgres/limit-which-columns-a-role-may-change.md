---
number: 187
id: postgres/limit-which-columns-a-role-may-change
title: Limit which columns a role may change
kind: rule
summary: Row-level security decides about rows, not columns; where roles may change different fields, a trigger or a column grant refuses the others.
scope: stack
applies_to: [postgres]
tags: [row-level-security, permissions]
params: {}
requires: []
conflicts: []
related:
  - postgres/audit-columns-are-stamped-by-the-database
  - supabase/row-level-security-on-every-exposed-table
  - web/never-trust-the-client
enforced_by: []
status: draft
---

## Rule

An update policy that lets a user change a row lets them change every column of it. When permissions
differ by field, add a `BEFORE UPDATE` trigger that:

- works out which columns changed by comparing the old and the new row, not from a fixed list of
  names;
- compares them with the list the caller's permission allows, and raises an error for any other.

A column that nobody has listed is thus refused. When the difference is between database roles, not
between users of one role, column grants are enough: revoke `UPDATE` on the table from the role, then
`GRANT UPDATE (column)`. While the role still holds the grant on the table, it may change every column.

## Why

A user who may approve an entry could also change its owner in the same request. The interface has
no such field, but the API accepts it.

## Notes

The column grant was added in extraction and tested.

Corrected in review (2026-12-23): the rule did not say that the grant on the table must be revoked first.

## Further reading

- [PostgreSQL, REVOKE](https://www.postgresql.org/docs/current/sql-revoke.html): while a role holds a privilege on the table, revoking it
  from single columns has no effect.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/security-review/SKILL.md#L219)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Enforce fine-grained column scope with BEFORE UPDATE triggers
  origin: unknown
  backed_by: stated
```

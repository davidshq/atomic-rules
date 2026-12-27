---
number: 183
id: postgres/database-stamps-audit-columns
title: Audit columns are stamped by the database
kind: rule
summary: Columns such as `reviewed_by` are set by a trigger from the signed-in user, and a value the client sends for them is refused or overwritten.
scope: stack
applies_to: [postgres]
tags: [audit, permissions]
params: {}
requires: []
conflicts: []
related:
  - postgres/limit-columns-per-role
  - postgres/roles-that-act-can-write-the-audit-log
enforced_by: []
status: draft
---

## Rule

Who did something, and when, is written by a `BEFORE UPDATE` trigger from the caller's identity
(`auth.uid()` in Supabase) and `now()`, only when the status really changes. The client never sends
these columns.

Also refuse an update that changes an audit column without the status change. A trigger declared
`BEFORE UPDATE OF status` does not run for such an update.

Where the identity comes from the database role, the trigger function runs with the rights of the caller,
not of its owner.

## Why

A client that is allowed to update the row can write any name into `reviewed_by`. A record that the
recorded person can change proves nothing.

## Notes

The second paragraph was added in extraction and tested: with only the source's trigger, an update
that sets `reviewed_by` alone goes through. In the source a second trigger on the same table limits
the columns.

Corrected in review (2026-12-27): whose rights the trigger function runs with moved from these notes to the
rule.

## Further reading

- [PostgreSQL, trigger functions](https://www.postgresql.org/docs/current/plpgsql-trigger.html): an example trigger that stamps the user and
  the time into the row.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Use BEFORE UPDATE triggers for unforgeable audit attribution
  origin: unknown
  backed_by: stated
```

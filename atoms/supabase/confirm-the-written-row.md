---
number: 257
id: supabase/confirm-the-written-row
title: A write confirms the row it changed
kind: rule
summary: Ask each update, insert or delete to return the affected row; "no row" is a failure, unless a deleted row turns out to be gone already.
scope: stack
applies_to: [supabase]
tags: [silent-failures]
params: {}
requires: []
conflicts: []
related:
  - postgres/update-needs-select-policy
  - code/no-success-after-failure
  - code/check-the-real-state-before-a-critical-action
enforced_by: []
status: draft
---

## Rule

End a write to a single row with `.select().single()`, and throw if there is an error or no data.
For a write to several rows, compare the number returned with the number expected. In plain SQL, use
`RETURNING` or check the number of affected rows.

For a delete that returns no row, look whether the row is still there, with rights that can see it. If it is
gone, the goal is met: report success. If it is still there, the delete was refused: report the failure.

## Why

An update that matches no row, because the id is wrong or a policy hides the row, is not an error to
the database. The user is told that the change was saved.

## Notes

The advice for several rows and for plain SQL was added in extraction.

Added in review (2026-12-27), not in the source: a delete that returns no row.

## Further reading

- [Supabase, JavaScript update](https://supabase.com/docs/reference/javascript/update): updated rows are not returned unless
  the call ends with `.select()`.
- [PostgreSQL, returning data from modified rows](https://www.postgresql.org/docs/current/dml-returning.html): the `RETURNING` clause.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Always Verify Database Mutations
  origin: unknown
  backed_by: stated
```

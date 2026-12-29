---
number: 257
id: database/confirm-the-written-row
title: A write confirms the row it changed
kind: rule
summary: Ask each update, insert or delete to return the affected row; "no row" is a failure, unless a deleted row turns out to be gone already.
scope: universal
applies_to: []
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

After a write, check the number of affected rows, or have the write return them (`RETURNING`), and
compare that with the number expected. One row expected and none matched is a failure. With the Supabase
client, end a write to a single row with `.select().single()`, and throw if there is an error or no data.

Two cases look the same but are not failures: MySQL by default does not count a row that already held the
new values, and an insert with `ON CONFLICT DO NOTHING` returns no row when the row exists.

For a delete that returns no row, look whether the row is still there, with rights that can see it. If it is
gone, the goal is met: report success. If it is still there, the delete was refused: report the failure.

## Why

An update that matches no row, because the id is wrong or a policy hides the row, is not an error to
the database. The user is told that the change was saved.

## Notes

The advice for several rows and for plain SQL was added in extraction.

Added in review (2026-12-27), not in the source: a delete that returns no row, the general form of the
rule, and the two cases that are not failures. The source is about Supabase.

## Further reading

- [Supabase, JavaScript update](https://supabase.com/docs/reference/javascript/update): updated rows are not returned unless
  the call ends with `.select()`.
- [PostgreSQL, returning data from modified rows](https://www.postgresql.org/docs/current/dml-returning.html): the `RETURNING` clause.
- [MySQL, mysql_affected_rows()](https://dev.mysql.com/doc/c-api/8.4/en/mysql-affected-rows.html): an update counts only the
  rows that were actually changed, unless the client asks for the rows found.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Always Verify Database Mutations
  origin: unknown
  backed_by: stated
```

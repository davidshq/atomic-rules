---
number: 184
id: postgres/check-every-query-when-a-policy-changes
title: Check every query when a policy changes
kind: rule
summary: Before changing a row-level security policy, find all queries on that table and check each for every role; a hidden row causes no error, only a wrong result.
scope: stack
applies_to: [postgres, supabase]
tags: [row-level-security]
params: {}
requires: []
conflicts: []
related:
  - database/find-every-function-that-checks-a-rule
  - supabase/row-level-security-on-every-exposed-table
enforced_by: []
status: draft
---

## Rule

A policy applies to every query on its table. When you add, change or drop one, search the code for
all reads and writes of that table. For each, say what each role now gets. Look first at counts,
totals and admin pages. If a number must cover rows that the user may not see, take it from a
function or an aggregate table made for that.

## Why

Rows that a policy hides are missing without an error. A count then returns a smaller number, and
the code goes on with it.

## Seen in practice

A table was limited to each user's own rows. The admin's check for "is this tag still in use" then
counted only the admin's own rows.

## Further reading

- [PostgreSQL, CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html): typically no error occurs when a policy hides
  a row.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Audit All Queries When Changing RLS Policies
  origin: unknown
  backed_by: incident
```

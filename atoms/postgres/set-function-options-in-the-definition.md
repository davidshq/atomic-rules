---
number: 192
id: postgres/set-function-options-in-the-definition
title: Set function options in the definition, never by ALTER
kind: rule
summary: Put a function's search_path and other SET options inside CREATE FUNCTION; a later CREATE OR REPLACE drops any option applied by ALTER FUNCTION.
scope: stack
applies_to: [postgres]
tags: [functions, security]
params: {}
requires: []
conflicts: []
related:
  - database/find-every-function-that-checks-a-rule
  - tooling/forward-only-gate-from-a-watermark
enforced_by: []
status: draft
---

## Rule

Write `SET search_path = ...` and any other per-function setting in the function's own definition. Do not
apply it afterwards with `ALTER FUNCTION ... SET`. This holds for every function, not only
`SECURITY DEFINER` ones.

## Why

`CREATE OR REPLACE FUNCTION` replaces the whole definition, SET clauses included, so an option applied by
ALTER lasts only until the next replace. A catalog check catches the loss at verify time; the rule
prevents it at writing time.

## Seen in practice

One migration pinned the search path of 26 validator functions by ALTER; a later migration added one key
to one of them with a full-body replace and silently removed its pin. Nobody noticed for four weeks,
because the catalog check only looked at DEFINER functions. The check was widened to all functions in the
same change.

## Notes

A SET clause stops PostgreSQL from inlining a simple SQL function. In a test on PostgreSQL 18, a lookup by
primary key through such a function read the whole table.

Added in review (2026-12-23), not in the source: the note on inlining.

## Further reading

- [PostgreSQL, CREATE FUNCTION](https://www.postgresql.org/docs/current/sql-createfunction.html): why a security definer function needs a
  safe `search_path`, set with the `SET` clause.
- [PostgreSQL wiki, inlining of SQL
  functions](https://wiki.postgresql.org/wiki/Inlining_of_SQL_functions): a function with a SET clause is
  not inlined.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/supabase-patterns.mdc
  locator: SQL paragraph
  origin: unknown
  backed_by: incident
  date: 2026-09-01
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: supabase-patterns search_path placement entry
  origin: unknown
  backed_by: incident
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Set search_path on All Functions
  origin: unknown
  backed_by: stated
```

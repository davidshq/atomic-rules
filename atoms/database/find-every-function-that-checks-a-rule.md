---
number: 103
id: database/find-every-function-that-checks-a-rule
title: Find every function that checks a rule before changing it
kind: procedure
summary: When changing an access rule in the database, list every function and policy on that table from the catalog, then mark each updated or left on purpose.
scope: universal
applies_to: []
tags: [permissions, functions, policies]
params: {}
requires: []
conflicts: []
related:
  - postgres/set-function-options-in-the-definition
  - testing/guard-non-behavioral-code-structurally
  - database/commit-a-stamped-schema-snapshot
enforced_by: []
status: draft
---

## Steps

1. When you change who may see or do something, and the database checks that rule in more than one
   function, policy, view or trigger, find every one of them that reads the same table. Ask the
   database's catalog, which holds what is installed now (in Postgres, `pg_proc` for function bodies
   and `pg_policies` for row-level security), or a committed schema snapshot whose stamp shows it is
   current. Do not search the migration files: they hold every old copy of each function, and you
   cannot tell which one is current.
2. In the change, list each object you found and say what happened to it: updated to the new rule,
   or left as it was on purpose, with the reason.
3. Add a test for each object the new rule applies to, so one that was missed makes a test fail.

## Why

A rule checked in several places is changed in the ones the author remembers. The rest keep the old
rule, and nothing fails until a user meets the difference. The catalog lists them all in one query.

## Seen in practice

A sharing change updated two of the four functions that handle pinned items and missed the other two.
Both were found by accident, months apart. One catalog query over the twelve functions touching that
table would have shown all of them at once.

## Notes

Added in review (2026-12-21), not in the source: the committed schema snapshot as an alternative to
the catalog.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/sql-expert-review.mdc
  locator: Predicate drift paragraph
  origin: unknown
  backed_by: incident
  date: 2026-06-24
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: sql-expert-review entry, predicate drift trigger
  origin: unknown
  backed_by: incident
```

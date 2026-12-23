---
id: database/set-function-options-in-the-definition
title: Set function options in the definition, never by ALTER
kind: rule
summary: Put a function's search_path and other SET options inside CREATE FUNCTION; a later CREATE OR REPLACE drops any option applied by ALTER FUNCTION.
scope: stack
applies_to: [postgres]
tags: [postgres, functions, security]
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

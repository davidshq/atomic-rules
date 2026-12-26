---
number: 291
id: testing/guard-non-behavioral-code-structurally
title: Guard code that changes no result with a structural check
kind: rule
summary: Code that exists for speed or safety but changes no output, such as an index-reaching predicate, needs a check that it is present and a comment why.
scope: universal
applies_to: []
tags: [performance, regressions]
params: {}
requires: []
conflicts: []
related:
  - database/find-every-function-that-checks-a-rule
  - testing/prove-a-new-check-can-fail
enforced_by: []
status: draft
---

## Rule

- Some code changes how fast or how safely a result is produced but not the result: a predicate that lets
  the query planner use a partial index, a redundant check that keeps a fast path. Behavioral tests pass
  with or without it, so they cannot protect it.
- Protect it structurally: a check that asserts it is present in the deployed code (for a database, in the
  stored function body).
- Comment it where it lives, saying why it looks redundant, or the next editor removes it.

## Why

Behavioral tests see results, not how they were produced, so they pass when such code is removed.
Asserting on the query plan is a weak substitute on small test data, where the planner may choose any
index.

## Seen in practice

A rewrite of a full-text search function dropped the predicate that reached its index. Result counts,
permission scenarios and contract tests all still passed, and only the query plan changed. Nothing
noticed for six weeks.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/CONTRIBUTING.md#L502) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/sql-expert-review.mdc
  locator: pgls paragraph, partial-index predicates
  origin: unknown
  backed_by: incident
  date: 2026-07-01
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: sql-expert-review entry, planner-only predicates trigger
  origin: unknown
  backed_by: incident
```

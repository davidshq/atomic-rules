---
number: 190
id: postgres/repeat-a-partial-indexs-condition-in-the-query
title: Repeat a partial index's condition in the query
kind: rule
summary: To use a partial index, a query must state the index's condition itself; a check hidden inside a function does not count, so comment the repetition.
scope: stack
applies_to: [postgres]
tags: [indexes, performance]
params: {}
requires: []
conflicts: []
related:
  - testing/guard-non-behavioral-code-structurally
  - code/name-a-condition-that-is-not-obvious
  - database/aggregate-in-the-database
enforced_by: []
status: draft
---

## Rule

PostgreSQL uses a partial index (`CREATE INDEX ... WHERE deleted_at IS NULL`) only if it can see
that the query's own conditions imply the index's condition. Write that condition in the query, even
when a helper function the query calls already enforces it.

Put a comment beside it that names the index, and guard it with a check on the query's text or plan.
A test of the results cannot notice when it goes missing.

## Why

The planner cannot look into a procedural function. Without the repeated condition the result is the
same and the query reads the whole table; and because the condition looks redundant, the next person
to tidy the code removes it.

## Further reading

- [PostgreSQL, partial indexes](https://www.postgresql.org/docs/current/indexes-partial.html): the index is used only if the query's
  condition is recognized as implying the index's.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/sql-expert-review.mdc
  locator: pgls, "A predicate that exists to reach a PARTIAL index must be inline in the query"
  origin: unknown
  backed_by: stated
```

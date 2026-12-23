---
id: web/query-keys-hold-every-input
title: A query key holds every input that changes the result
kind: rule
summary: Put each filter, sort, page, user and role the query depends on into its cache key, and build keys with a shared factory, never ad hoc arrays.
scope: stack
applies_to: [tanstack-query]
tags: [caching, state, silent-failures]
params: {}
requires: []
conflicts: []
related:
  - web/server-state-stays-out-of-the-ui-store
enforced_by: []
status: draft
---

## Rule

- A query's cache key contains everything that changes its result: filters, sort, page, the user,
  and the role or mode when the query branches on it. When you add a parameter to a query, add it to
  the key in the same edit.
- Build keys with the project's key factory, from broad to narrow (`all`, `lists`, `list(filters)`),
  and use the same factory to invalidate.
- After a mutation, invalidate every query that shows what it changed.

## Why

An input missing from the key makes two different questions share one answer: the second user or
filter is shown the first one's data. A key typed by hand in two places drifts, and the invalidation
then matches nothing, without an error.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/tanstack-query-standards.mdc
  locator: Query keys, Best practices
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Query Key Hierarchical Structure
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/dos-and-donts-local-standards.mdc
  locator: Don't (app), hardcoded query key arrays
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: Always Use Query Key Helpers; Include All Variables That Affect Query Results
  origin: unknown
  backed_by: stated
```

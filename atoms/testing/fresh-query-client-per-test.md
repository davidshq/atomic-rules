---
id: testing/fresh-query-client-per-test
title: A fresh query client for each test
kind: rule
summary: Give each test its own query client with retries off and no caching, so that no answer leaks between tests and an error shows at once.
scope: stack
applies_to: [tanstack-query]
tags: [react, isolation]
params: {}
requires: []
conflicts: []
related:
  - testing/each-test-sets-up-its-own-state
  - testing/reset-module-singletons-between-tests
  - web/query-keys-hold-every-input
enforced_by: []
status: draft
---

## Rule

Create the query client for a test in one shared helper, new for each test, with `retry: false`,
`gcTime: 0`, `staleTime: 0` and no refetch on window focus. Never import the application's client
into a test.

## Why

A shared client hands one test the answers of the test before it. With retries on, a test of the
error state waits through all of them and often runs into its time limit.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: Use `createTestQueryClient` for Test Isolation
  origin: unknown
  backed_by: stated
```

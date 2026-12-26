---
number: 289
id: testing/fresh-query-client-per-test
title: A fresh query client for each test
kind: rule
summary: Give each test its own query client with retries off, so that no answer leaks between tests and an error shows at once.
scope: stack
applies_to: [tanstack-query]
tags: [react, isolation]
params: {}
requires: []
conflicts: []
related:
  - testing/test-isolation
  - testing/reset-module-singletons-between-tests
  - web/query-keys-hold-every-input
enforced_by: []
status: draft
---

## Rule

Create the query client for a test in one shared helper, new for each test, with `retry: false`,
`gcTime: Infinity`, `staleTime: 0` and no refetch on window focus. Never import the application's client
into a test.

## Why

A shared client hands one test the answers of the test before it. With retries on, a test of the
error state waits through all of them and often runs into its time limit. With
`gcTime: 0`, data that a test puts into the cache is removed before a component reads it.

## Notes

Corrected in review (2026-12-23): the source sets `gcTime: 0`. Tested with TanStack Query: data put into the
cache was gone after 20 ms, and stayed with `Infinity`. The new client is what isolates the tests.

## Further reading

- [TkDodo: Testing React Query](https://tkdodo.eu/blog/testing-react-query): a new client for each test, with
  retries off, by a maintainer of the library.
- [TanStack Query: Testing](https://tanstack.com/query/latest/docs/framework/react/guides/testing): the same
  advice in the official guide.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/react-native/testing.md#L42)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: Use `createTestQueryClient` for Test Isolation
  origin: unknown
  backed_by: stated
```

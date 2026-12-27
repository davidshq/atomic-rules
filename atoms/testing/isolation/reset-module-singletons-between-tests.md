---
number: 328
id: testing/reset-module-singletons-between-tests
title: Reset module-level singletons between tests
kind: rule
summary: Give each module that keeps a connection, client or cache at module level a reset helper, and call it after each test.
scope: universal
applies_to: []
tags: [isolation, state, flaky-tests]
params: {}
requires: []
conflicts: []
related:
  - code/no-test-hooks-in-production-code
  - testing/confirm-a-red-first
enforced_by: []
status: draft
---

## Rule

A module that holds a database connection, a client, a store or a cache at module level exports a
reset helper, and every suite that uses the module calls it in `afterEach`. When you add such a
singleton, add its reset in the same change. Where the test runner can reload modules between tests, you
can do that instead of adding a helper.

## Why

State kept at module level outlives the test that set it. The next test then passes or fails
depending on what ran before it, which shows up as flakiness that nobody can reproduce alone.

## Seen in practice

A review traced occasional flaky tests to three singletons: a database connection, an API client and
a memoization cache.

## Notes

A reset helper is an export that only tests use. It is the exception that
`code/no-test-hooks-in-production-code` allows.

Corrected in review (2026-12-27): reloading modules instead moved from these notes to the rule.

## Further reading

- [Vitest: resetModules](https://vitest.dev/api/vi.html): it clears the cache of modules, so that a new import
  starts from a clean state.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Testing - Reset module-level singletons between tests
  origin: unknown
  backed_by: incident
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/testing-standards.mdc
  locator: Testing philosophy, Isolation; Zustand, second bullet
  origin: unknown
  backed_by: stated
```

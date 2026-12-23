---
id: testing/each-test-sets-up-its-own-state
title: Each test sets up its own state
kind: rule
summary: A test covers one feature, passes alone and in any order, and prepares and cleans up its own environment in the setup and teardown hooks.
scope: universal
applies_to: []
tags: [isolation, readability]
params: {}
requires: []
conflicts: []
related:
  - testing/restore-global-state-even-when-a-test-fails
  - testing/reset-module-singletons-between-tests
enforced_by: []
status: draft
---

## Rule

- Test one feature in each test.
- No test needs another to have run before it.
- Prepare what the test needs in the setup hook, and remove everything it left behind in the teardown
  hook.

## Why

A test that depends on another passes or fails with the order and the selection of the run. It cannot
be run alone to find a fault, and one failure turns into many.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: TESTING.md
  locator: Functional tests, Guidelines, second bullet
  origin: unknown
  backed_by: stated
```

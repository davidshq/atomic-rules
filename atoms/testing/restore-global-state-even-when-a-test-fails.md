---
id: testing/restore-global-state-even-when-a-test-fails
title: Restore global state even when the test fails
kind: rule
summary: A test that changes PATH, the environment, the clock or the current folder saves the old value and restores it in teardown, not in its last line.
scope: universal
applies_to: []
tags: [isolation, cleanup]
params: {}
requires: []
conflicts: []
related:
  - testing/reset-module-singletons-between-tests
  - testing/each-test-sets-up-its-own-state
enforced_by: []
status: draft
---

## Rule

A test that changes something the whole process shares (`PATH`, another environment variable, the
current folder, the clock, the locale) saves the original in its setup and restores it in the
teardown, which runs after a failure too. Do not restore it in the test's own last line.

## Why

A failed assertion ends the test before its last line. The change then leaks into every later test,
and one failure is reported as many.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 44
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/testing/TEST_PATTERNS.md
  locator: 5. Test Setup and Teardown
  origin: unknown
  backed_by: stated
```

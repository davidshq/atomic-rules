---
number: 353
id: testing/update-every-test-of-changed-behavior
title: Update every test of changed behavior
kind: rule
summary: When behavior changes, search the whole test tree for the old message, flag or value, update every match, and search again to confirm that none is left.
scope: universal
applies_to: []
tags: [behavior-changes, search]
params: {}
requires: []
conflicts: []
related:
  - testing/never-weaken-a-check-to-make-it-pass
  - testing/new-logic-ships-with-its-test
  - testing/keep-a-code-to-test-table
enforced_by: []
status: draft
---

## Rule

When a change alters something tests assert on (a message, a flag, a default, an exit code, a path,
a name):

1. Search the whole test tree, with its helpers and fixtures, for the old form, before editing.
2. Update every match that refers to the old behavior, not only the ones that failed.
3. Search again and confirm that no stale reference is left.

This is part of the same change. A refactoring that changes no observable behavior needs no test
updates; if you are not sure, run the related tests.

## Why

The first failing assertion is rarely the only one. Tests that are skipped, tagged slow or not run
locally keep the old expectation and fail later, for somebody else.

## Notes

This is for a behavior change the user asked for. When a test fails and no behavior change was
intended, `testing/never-weaken-a-check-to-make-it-pass` applies.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/update-related-tests.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/testing.mdc
  locator: '"When code behavior changes, update related tests"'
  origin: unknown
  backed_by: stated
```

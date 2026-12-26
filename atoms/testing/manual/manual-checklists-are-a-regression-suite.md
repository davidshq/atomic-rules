---
number: 298
id: testing/manual-checklists-are-a-regression-suite
title: Manual checklists are a regression suite
kind: rule
summary: Never remove a manual checklist row because an automated test covers it; record that on the row. Change or remove it only when the feature changes.
scope: universal
applies_to: []
tags: [manual-testing, regressions, coverage]
params: {}
requires: []
conflicts: []
related:
  - testing/keep-manual-scenarios-mapped-to-code
  - testing/record-only-the-coverage-actually-run
enforced_by: []
status: draft
---

## Rule

Manual test checklists are a regression suite: they grow with the product, and a row is never removed
because an automated test covers it. When a test starts to cover a row, record that on the row. It changes
who runs the step, not whether it is in the suite. Change or remove a row only when the behavior it
describes changes or is removed.

## Why

A deleted row is a behavior nobody checks any more, and the automated test that replaced it may cover
only part of what the row promised.

## Notes

Added in review (2026-12-22), not in the source: the Why. Corrected in review (2026-12-22): the source says
rows are never retired, which also read as keeping rows for behavior that no longer exists.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/manual-testing-docs.mdc
  locator: second paragraph
  origin: unknown
  backed_by: stated
  date: 2026-07-09
```

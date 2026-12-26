---
number: 75
id: code/refactors-ship-as-their-own-changes
title: Refactors ship as their own changes
kind: rule
summary: Open a refactor-only change only when asked; a wanted refactor ships on its own, not mixed into feature work.
scope: universal
applies_to: []
tags: [refactoring, scope, review]
params: {}
requires: []
conflicts: []
related:
  - code/no-drip-conversions
  - workflow/ask-before-structural-churn
  - git/bulk-reformat-in-its-own-commit
enforced_by: []
status: draft
---

## Rule

- Do not open refactor-only changes unless the user asked for cleanup.
- A wanted refactor ships as its own change, not mixed into feature work. It states "no user-facing
  behavior changes" as a claim the existing tests can check.
- Small, local extractions the feature needs still ride along with the feature.

## Why

A refactor mixed into a feature hides the behavior change among moved lines, and the reviewer can check
neither. On its own, a refactor is checked by one question: do the existing tests still pass unchanged?

## Notes

Added in review (2026-12-21), not in the source: the Why.

## Further reading

- [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html): advises separate
  changes for refactorings, and lets small cleanups ride along.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/pragmatic-refactoring.mdc
  locator: refactor-only PR sentences
  origin: unknown
  backed_by: stated
  date: 2026-06-23
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0053-refactors-ship-as-their-own-changes.md
  locator: Decision
  origin: unknown
  backed_by: stated
```

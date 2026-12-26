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

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md#L307)
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/docs/workflows.md#L466)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/CLAUDE.md#L310)
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/skills/safe-refactor/SKILL.md#L10)
- [KentBeck/BPlusTree3](../../../research/415--KentBeck--BPlusTree3--2026-12-23.md)
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/AGENTS.md#L32)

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

---
id: testing/manual-checklists-are-a-regression-suite
title: Manual checklists are a regression suite
kind: rule
summary: Manual checklist rows are never retired; when an automated test covers one, record that on the row instead of deleting it.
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
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/manual-testing-docs.mdc
    locator: second paragraph
    origin: unknown
    backed_by: stated
    date: 2026-07-09
---

## Rule

Manual test checklists are a regression suite: they grow with the product, and rows are never retired.
When an automated test starts to cover a row, record that on the row. It changes who runs the step, not
whether it is in the suite.

## Why

A deleted row is a behavior nobody checks any more, and the automated test that replaced it may cover
only part of what the row promised.

## Notes

Added in review (2026-12-22), not in the source: the Why.

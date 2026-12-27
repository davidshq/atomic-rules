---
number: 348
id: testing/tests-call-code-the-way-production-does
title: Tests call code the way production does
kind: rule
summary: Give a function under test the same arguments and context its real callers pass; look the callers up first instead of using empty or default values.
scope: universal
applies_to: []
tags: [test-data, coverage]
params: {}
requires: []
conflicts: []
related:
  - testing/test-at-the-layer-that-can-see-the-behavior
  - testing/checks-perform-the-key-action
enforced_by: []
status: draft
---

## Rule

Before writing a test for a function, look at how its real callers call it. Use the same arguments,
with realistic values. Do not leave out an argument or pass an empty one because the function
happens to accept it, except in a test of exactly that case.

When callers begin to pass something new, change the tests to pass it too.

## Why

A test with empty or missing arguments runs the function and counts as coverage, but it takes a path
that production never takes. The path that production does take stays untested.

## Seen in practice

All tests of one function passed an empty location name. A production call that left the name out
was therefore never noticed, and neither was the separate state kept for each location.

## In other rule sets

- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/core-tools/bmad-review/references/lens-verification-gap.md#L57) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 7, Test Coverage Should Match Code Paths
  origin: unknown
  backed_by: incident
```

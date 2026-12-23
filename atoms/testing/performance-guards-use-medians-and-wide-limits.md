---
id: testing/performance-guards-use-medians-and-wide-limits
title: Performance guards use medians and wide limits
kind: rule
summary: A test that guards against slow code warms up, takes the median of several runs, and fails only far above the normal time, to catch a changed algorithm.
scope: universal
applies_to: []
tags: [performance]
params: {}
requires: []
conflicts: []
related:
  - testing/noisy-timings-report-exact-sizes-block
  - testing/benchmark-with-interleaved-runs
enforced_by: []
status: draft
---

## Rule

When a test in the normal suite asserts a duration, run the code a few times first without
measuring, then compare the median of several runs with a limit several times the usual value.
Measure it before other tests in the file fill the database.

## Why

Such a test should find code that became quadratic, not code that became 10 percent slower. A tight
limit fails on a busy machine and is soon deleted.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/TESTING.md
  locator: Regression Guards
  origin: unknown
  backed_by: stated
```

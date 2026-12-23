---
id: testing/noisy-timings-report-exact-sizes-block
title: Noisy timings report, exact sizes block
kind: rule
summary: In CI, let a benchmark that varies from run to run report without failing the build, and let a value that is exact, such as bundle size, block.
scope: universal
applies_to: []
tags: [performance, ci]
params: {}
requires: []
conflicts: []
related:
  - testing/benchmark-with-interleaved-runs
  - tooling/start-a-new-check-report-only
  - testing/performance-guards-use-medians-and-wide-limits
enforced_by: []
status: draft
---

## Rule

Sort performance checks by how much they vary on an unchanged commit. A measured time on a shared CI
machine varies: it reports, and never fails the build. A size in bytes does not: set the limit just
above the current value, and let it fail the build. Keep the limits in one file, and lower them when
the value improves.

## Why

A timing that fails at random teaches people to press "run again", and the real regression gets the
same treatment. A size check has no such noise, so it can be strict.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: src/test/performance/README.md
  locator: Bundle Size Tests (Required); Performance Benchmarks (Optional)
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/TESTING.md
  locator: Performance Thresholds
  origin: unknown
  backed_by: stated
```

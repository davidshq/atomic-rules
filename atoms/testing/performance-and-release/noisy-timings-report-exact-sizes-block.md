---
number: 315
id: testing/noisy-timings-report-exact-sizes-block
title: Noisy timings report, exact sizes block
kind: rule
summary: Let a benchmark that varies report without failing the build, and an exact value such as bundle size block; a timing blocks only as a median far over its limit.
scope: universal
applies_to: []
tags: [performance, ci]
params: {}
requires: []
conflicts: []
related:
  - testing/benchmark-with-interleaved-runs
  - tooling/start-a-new-check-report-only
enforced_by: []
status: draft
---

## Rule

Sort performance checks by how much they vary on an unchanged commit. A measured time on a shared CI
machine varies: it reports, and does not fail the build. A size in bytes does not: set the limit just
above the current value, and let it fail the build. Keep the limits in one file, and lower them when
the value improves.

The one timing that may fail the build is a guard against code that became far slower. Run the code a
few times first without measuring, then compare the median of several runs with a limit several times
the usual value. Measure it before other tests in the file fill the database.

## Why

A timing that fails at random teaches people to press "run again", and the real regression gets the
same treatment. A size check has no such noise, so it can be strict. A guard with a wide limit finds
code that became quadratic, not code that became 10 percent slower; a tight limit fails on a busy
machine and is soon deleted.

## Notes

Merged in review (2026-12-23): `testing/performance-guards-use-medians-and-wide-limits` was folded into this
atom.

## Further reading

- [web.dev: Performance budgets 101](https://web.dev/articles/performance-budgets-101): what to set limits for.
- [Size Limit](https://github.com/ai/size-limit): a tool that fails a pull request when the size passes the
  limit.

## In other rule sets

- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/references/perf.md#L10) (part)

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
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/TESTING.md
  locator: Regression Guards
  origin: unknown
  backed_by: stated
```

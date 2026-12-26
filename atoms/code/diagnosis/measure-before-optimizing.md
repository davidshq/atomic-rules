---
number: 509
id: code/measure-before-optimizing
title: 'No premature optimization: measure before optimizing'
kind: rule
summary: Make code more complex for speed only where a measurement shows the time goes, measure again afterwards, and take the change out if it did not help.
scope: universal
applies_to: []
tags: [performance, premature-optimization]
params: {}
requires: []
conflicts: []
related:
  - code/yagni
  - code/kiss
  - react/memoize-only-after-measuring
  - testing/benchmark-with-interleaved-runs
  - workflow/undo-a-fix-that-did-not-help
enforced_by: []
status: draft
---

## Rule

- Write the clear version first. Do not add a cache, a pool, batching, concurrency or a hand-tuned loop
  because the code might be slow.
- When something is too slow, find out where the time goes with a profiler, a trace or a query plan, on
  data and load like the real ones. Do not guess from reading the code.
- Change the part the measurement points at, then measure again the same way. If the gain is not clear,
  take the change out.
- Report the numbers before and after. If you could not measure, say so, and do not call the change faster.

This is no excuse for a design known to be slow. Choose a fitting algorithm and data structure from the
start, and do not put a query or a network call inside a loop where one call for all items would do. For a
decision that is costly to reverse, measure a small prototype first.

## Why

Most of a program's time is spent in a small part of its code, and even experienced programmers guess
wrong about which part. An optimization in the wrong place makes the code harder to read and gains
nothing, and without a second measurement nobody finds out.

## Notes

`react/memoize-only-after-measuring` is this rule for React, and `testing/benchmark-with-interleaved-runs`
says how to compare the two measurements fairly.

Written at the library owner's request, not extracted from a repo. The wording and the exceptions are the
agent's.

## Further reading

- [Yet Another Optimization Article](https://martinfowler.com/ieeeSoftware/yetOptimization.pdf): Martin Fowler on
  using a profiler, measuring before and after, and the exceptions for early design and remote calls.
- [Program optimization](https://en.wikipedia.org/wiki/Program_optimization): Knuth's "premature optimization"
  quotation, and how it is misused to reject all optimization.

## Sources

```yaml
- repo: local
  commit: none
  path: session
  locator: request for a general atom on measuring before optimizing
  origin: user
  backed_by: stated
  date: 2026-12-25
```

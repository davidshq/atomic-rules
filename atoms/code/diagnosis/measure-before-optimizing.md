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
  - react/callbacks-stay-out-of-effect-dependencies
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
- In React, write components without `memo`, `useMemo` and `useCallback`, and add one only when a profile
  shows that it helps. If the project uses the React compiler, check first whether it already covers the case.

This is no excuse for a design known to be slow. Choose a fitting algorithm and data structure from the
start, and do not put a query or a network call inside a loop where one call for all items would do. For a
decision that is costly to reverse, measure a small prototype first.

## Why

Most of a program's time is spent in a small part of its code, and even experienced programmers guess
wrong about which part. An optimization in the wrong place makes the code harder to read and gains
nothing, and without a second measurement nobody finds out. Each `useMemo` or `useCallback` in React also
adds a dependency list that can be wrong.

## Notes

`testing/benchmark-with-interleaved-runs` says how to compare the two measurements fairly.

Written at the library owner's request, not extracted from a repo, except for the bullet on React. The
wording and the exceptions are the agent's.

Merged in review (2026-12-26): `react/memoize-only-after-measuring` was folded into this atom. Keep the
bullet on React in the Rule: in the atom tests, the general text alone did not stop every run from
memoizing out of habit, and with the bullet none did.

## Further reading

- [Yet Another Optimization Article](https://martinfowler.com/ieeeSoftware/yetOptimization.pdf): Martin Fowler on
  using a profiler, measuring before and after, and the exceptions for early design and remote calls.
- [Program optimization](https://en.wikipedia.org/wiki/Program_optimization): Knuth's "premature optimization"
  quotation, and how it is misused to reject all optimization.
- [React: useMemo](https://react.dev/reference/react/useMemo): use it only as a performance optimization, and
  how to tell whether a calculation is expensive.
- [React Compiler](https://react.dev/learn/react-compiler/introduction): it does this work at build time.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/performance-optimization/SKILL.md#L10): "Measure before optimizing ... Optimize only
  what measurements prove matters."
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/optimize.md#L238)
- [steipete/agent-scripts](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/skills/swiftui-performance-audit/references/demystify-swiftui-performance-wwdc23.md#L7)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/react-native/performance.md#L12) (part), in rules for React Native: "memoize callbacks/values passed to
  children with `useCallback`/`useMemo` only where they prevent real re-renders"
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/ts_js_tsx_jsx.md#L24) (part), in a review guide for React code: "Verify proper use of
  React.memo, useMemo, useCallback (based on performance analysis; avoid over-optimization)"

## Sources

```yaml
- repo: local
  commit: none
  path: session
  locator: request for a general atom on measuring before optimizing
  origin: user
  backed_by: stated
  date: 2026-12-25
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/REACT_BEST_PRACTICES.md
  locator: React.memo, useCallback, and useMemo
  origin: unknown
  backed_by: stated
```

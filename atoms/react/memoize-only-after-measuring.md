---
number: 202
id: react/memoize-only-after-measuring
title: 'No premature optimization: memoize only after measuring'
kind: rule
summary: Add `memo`, `useMemo` or `useCallback` when the profiler shows a slow render they fix, not as a habit; the React compiler already does most of it.
scope: stack
applies_to: [react]
tags: [performance, premature-optimization]
params: {}
requires: []
conflicts: []
related:
  - code/yagni
  - code/measure-before-optimizing
  - react/callbacks-stay-out-of-effect-dependencies
enforced_by: []
status: draft
---

## Rule

Write components without `memo`, `useMemo` and `useCallback`. Add one when a profile shows a
component that renders often with the same props, or an expensive calculation, and measure again
afterwards. If the project uses the React compiler, check first whether it already covers the case.

## Why

Each of them adds a dependency list that can be wrong, and most save less than they cost to read.

## Further reading

- [React: useMemo](https://react.dev/reference/react/useMemo): use it only as a performance optimization, and
  how to tell whether a calculation is expensive.
- [React Compiler](https://react.dev/learn/react-compiler/introduction): it does this work at build time.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/REACT_BEST_PRACTICES.md
  locator: React.memo, useCallback, and useMemo
  origin: unknown
  backed_by: stated
```

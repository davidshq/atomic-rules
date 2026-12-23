---
id: code/extract-on-the-second-copy
title: Extract shared logic on the second copy
kind: rule
summary: When two places repeat the same logic, extract it now; stop where sharing would need mode flags or optional props, and share only the identical core.
scope: universal
applies_to: []
tags: [dry, refactoring, design]
params: {}
requires: []
conflicts: []
related:
  - code/reuse-the-helper-that-exists
  - code/extract-when-responsibilities-pile-up
  - code/no-drip-conversions
  - workflow/dont-unify-deliberate-differences
enforced_by: []
status: draft
---

## Rule

- When two or more places repeat the same logic, extract it. Do not wait for a third copy, or for the
  copies to drift.
- Stop where sharing would need mode flags or a bag of optional props to cover real differences between
  callers. Share the identical core and keep the differences in each caller.
- Run the existing tests of every copy before you merge them, and again after: they show where the
  copies differ in ways the code does not make plain.
- A helper with only one caller is not this rule; that is premature abstraction.

## Why

Copies drift. A fix lands in the copy someone is looking at, and the other copy keeps the bug. Nothing
reminds anyone that the twin exists. "Wait for the rule of three" and "duplication is cheaper than the
wrong abstraction" are sound against forced sharing, but they also serve as excuses to leave known
copies in place when a clean seam exists.

## Seen in practice

A review found an Escape-key fix in one tooltip component that its near-twin never got; no commit had
ever touched both. The maintainer then set the default to favor shared code unless sharing itself
becomes the problem.

## Variants

A guide for a React codebase waits until a piece of interface appears in three places.

## Further reading

- [The wrong abstraction](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction): the other side;
  prefers duplication to a shared piece that needs a flag for each caller.
- [AHA programming](https://kentcdodds.com/blog/aha-programming): advises waiting until the common part
  is clear.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/pragmatic-refactoring.mdc
  locator: DRY default sentences
  origin: user
  backed_by: incident
  date: 2026-12-06
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: pragmatic-refactoring DRY default entry
  origin: user
  backed_by: incident
  date: 2026-12-06
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/test.mdc
  locator: Tests, fifth bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/REACT_BEST_PRACTICES.md
  locator: Extract Repeated UI Patterns into Reusable Components
  origin: unknown
  backed_by: stated
```

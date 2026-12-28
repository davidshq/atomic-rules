---
number: 37
id: code/dry
title: 'DRY: extract shared logic on the second copy'
kind: rule
summary: When two places repeat the same logic, extract it now; stop where sharing would need mode flags or optional props, and share only the identical core.
scope: universal
applies_to: []
tags: [dry, refactoring, design]
params: {}
requires: []
conflicts: []
related:
  - code/reuse-existing-helpers
  - code/single-responsibility
  - code/no-drip-conversions
  - workflow/keep-deliberate-differences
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

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md#L151): "Extract to a shared function"
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/common/coding-style.md#L25): "Extract repeated logic into shared functions or utilities"
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/mcp-builder/reference/node_mcp_server.md#L896), in a guide to MCP servers:
  "If you find yourself writing similar logic twice, extract it into a function"
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/code-review/SKILL.md#L46): "extract the shared shape, call it from both"
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/.pi/prompts/deslop.md#L18) (part):
  "Remove duplicated logic and put shared behavior at the appropriate existing layer."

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

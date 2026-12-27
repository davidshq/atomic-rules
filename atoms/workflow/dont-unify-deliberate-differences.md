---
number: 471
id: workflow/dont-unify-deliberate-differences
title: Do not unify parts of a product that differ on purpose
kind: rule
summary: Where two surfaces deliberately behave differently, do not merge them or make one match the other without a product decision; verify each on its own.
scope: universal
applies_to: []
tags: [refactoring, ui, scope]
params:
  surfaces: the parts of the product that deliberately differ
requires: []
conflicts: []
related:
  - workflow/preserve-behavior-unless-authorized
enforced_by: []
status: draft
---

## Rule

Some features deliberately differ between {{surfaces}}. Do not collapse them into one shared
component or interaction model, and do not make one behave like the other, unless the user has made
that product decision.

- Sharing building blocks underneath is fine, as long as each surface keeps its own behavior.
- Neither surface is the reference for the other. Verify each one, and screenshot each when the change
  is visible.
- A proposal or plan says which of the surfaces a change touches.

## Why

Two versions of the same feature look like duplication, and removing duplication looks like a pure
improvement. But each version may serve a different context, and the differences are the product.
Merging them is a product decision presented as a refactor.

## Variants

In the source, the surfaces are a single-page workspace and the ordinary server-rendered pages; a
sharing dialog exists on both, with different behavior.

## Further reading

- [The Wrong Abstraction](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction): duplication is far
  cheaper than the wrong abstraction.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Frontend, last bullet and its sub-bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: context, "Two UI surfaces deliberately differ"
  origin: unknown
  backed_by: stated
```

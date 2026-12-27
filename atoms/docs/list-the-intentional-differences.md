---
number: 127
id: docs/list-the-intentional-differences
title: List the intentional differences from the original
kind: rule
summary: When a program reimplements another, keep one document with every deliberate difference, unsupported feature and stub, each with its reason.
scope: universal
applies_to: []
tags: [compatibility, rewrite]
params: {}
requires: []
conflicts: []
related:
  - docs/keep-a-not-doing-list
  - workflow/dont-unify-deliberate-differences
  - testing/compare-with-the-old-version-before-calling-it-a-regression
enforced_by: []
status: draft
---

## Rule

In a rewrite, a port or a compatible replacement, keep one list of the places where it behaves
differently on purpose: what the original does, what this does, and why. Include what is left out,
and what is accepted but does nothing.

- Before you "fix" a difference, look in the list.
- Do not copy a fault of the original that hides the user's mistakes. List it as a difference
  instead.

## Why

Without the list, every difference looks like a bug. Someone makes it match again, or a user reports
it, and the reason has to be worked out each time.

## Further reading

- [Known Deviations from Black](https://docs.astral.sh/ruff/formatter/black/): such a list in practice, for
  a formatter that reimplements another.

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/adrs/ADR-0016-intentional-behavioral-differences.md
  locator: Policy
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/adrs/ADR-0014-scope-and-excluded-features.md
  locator: Context; Positive
  origin: unknown
  backed_by: stated
```

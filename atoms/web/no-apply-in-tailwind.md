---
id: web/no-apply-in-tailwind
title: No @apply in Tailwind
kind: rule
summary: Reuse a component, not a class made with `@apply`; keep the utilities in the markup, and use `@apply` only to restyle a third-party library.
scope: stack
applies_to: [tailwind]
tags: [css]
params: {}
requires: []
conflicts: []
related:
  - web/write-tailwind-class-names-in-full
  - code/extract-on-the-second-copy
enforced_by: []
status: draft
---

## Rule

When the same set of utility classes appears again, extract a component that holds them. Do not
collect them in a CSS class with `@apply`. The exception is markup you do not control, such as a
third-party widget that has to match your design.

## Why

A class built with `@apply` brings back what utilities were meant to remove: a name to invent, a
second file to open, and styles nobody dares to delete.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TAILWIND_BEST_PRACTICES.md
  locator: Prefer Utilities in Markup Over @apply
  origin: unknown
  backed_by: stated
```

---
number: 440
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
  - code/dry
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

## Further reading

- [Tailwind: functions and directives](https://tailwindcss.com/docs/functions-and-directives): `@apply`, shown
  on the classes of a third-party widget.
- [Tailwind 3: Reusing Styles](https://v3.tailwindcss.com/docs/reusing-styles): an opposing view for small parts
  such as a button in template languages, where a partial is too much.

## In other rule sets

- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/skills/ui-styling/SKILL.md#L242) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TAILWIND_BEST_PRACTICES.md
  locator: Prefer Utilities in Markup Over @apply
  origin: unknown
  backed_by: stated
```

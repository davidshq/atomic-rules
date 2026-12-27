---
number: 446
id: web/panes-respond-to-their-own-width
title: Panes respond to their own width
kind: rule
summary: Content in a pane the user can resize, or that is reused in places of different width, reflows by container query, not by the width of the window.
scope: stack
applies_to: [web]
tags: [css, responsive]
params: {}
requires: []
conflicts: []
related:
  - web/fix-overflow-at-the-flex-item
  - web/design-tokens-not-literals
enforced_by: []
status: draft
---

## Rule

Use a container query (`container-type: inline-size` on the pane, `@container (min-width: ...)`
inside it) for the layout of anything in a pane the user can resize or collapse, and for a component
that appears both in a wide page and in a sidebar.

Keep viewport media queries for the page's own frame: whether there is a sidebar at all, and how
many panes fit.

## Why

The window can be wide while the pane is narrow. A viewport breakpoint then picks the wide layout
and squeezes it, and dragging the divider changes nothing.

## Further reading

- [MDN: container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries): styles that depend on the size of a
  container instead of the window.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/container-queries/references/rule.md#L3)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/skills/ui-styling/references/tailwind-responsive.md#L227) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/design-system.mdc
  locator: Traps lint does not catch, "user-resized panes reflow"
  origin: unknown
  backed_by: stated
```

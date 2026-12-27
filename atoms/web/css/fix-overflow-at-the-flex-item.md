---
number: 428
id: web/fix-overflow-at-the-flex-item
title: Fix horizontal overflow at the flex item, not on the body
kind: rule
summary: 'When a page scrolls sideways, give the flex or grid children that must shrink `min-width: 0`, or let them wrap; do not hide the overflow on `body`.'
scope: stack
applies_to: [web]
tags: [css, layout]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When a layout is wider than the screen, find the element that does not shrink and fix it there:

- put `min-width: 0` on the flex or grid children that must shrink, truncate or scroll inside, and
  on each such parent up to the page shell. In a column layout, that includes the main area;
- let groups of links or chips wrap;
- give wide content, such as a table, a scroll container of its own.

Do not hide the problem with `overflow-x: hidden` on `body`. Check critical pages at a phone's
width, by comparing the document's scroll width with its client width.

## Why

Flex and grid items do not shrink below their content by default, so one long word or a wide table
pushes the whole page wider. Hiding the overflow on the body keeps the scroll bar away and cuts the
content off.

## Variants

In Tailwind the class is `min-w-0`. The source's browser tests have a helper that asserts no
horizontal overflow of the document.

## Further reading

- [CSS Flexible Box Layout, 4.5](https://www.w3.org/TR/css-flexbox-1/): why a flex item does not shrink below
  its content by default.
- [WCAG: Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html): content must fit a width of 320 CSS
  pixels without scrolling sideways, except for parts such as tables.

## In other rule sets

- [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/break-ui/SKILL.md#L100)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/qa/references/worst-case-values.md#L108)
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/skills/hallmark/references/craft.md#L35)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/flexbox-patterns/SKILL.md#L34)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/tailwind-standards.mdc
  locator: 'Flex items, min-size: auto, and horizontal overflow'
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/responsive-layout-local-standards.mdc
  locator: Verification
  origin: unknown
  backed_by: stated
```

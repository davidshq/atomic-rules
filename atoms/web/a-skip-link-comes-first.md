---
number: 412
id: web/a-skip-link-comes-first
title: A skip link comes first
kind: rule
summary: Make the first focusable element a link to the main content, hidden until it has the focus, on every page with a repeated header or menu.
scope: stack
applies_to: [web]
tags: [accessibility, keyboard]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
  - web/native-elements-before-aria
enforced_by: []
status: draft
---

## Rule

In the shared page layout, the first element that takes the focus is a link such as "Skip to main
content". It points at the `id` of the `main` element, and becomes visible when it has the focus.

## Why

Without it, a person who uses the keyboard tabs through the whole header and menu again on every
page.

## Further reading

- [WCAG technique G1](https://www.w3.org/WAI/WCAG22/Techniques/general/G1): a link at the top of each page
  to the main content is a sufficient way to meet "Bypass Blocks".
- [WebAIM: Skip Navigation Links](https://webaim.org/techniques/skipnav/): who needs the link, and why.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Skip Links for Keyboard Navigation
  origin: unknown
  backed_by: stated
```

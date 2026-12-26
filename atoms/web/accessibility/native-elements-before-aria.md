---
number: 435
id: web/native-elements-before-aria
title: Native elements before ARIA
kind: rule
summary: Use the HTML element that has the behavior built in (`button`, `a href`, `nav`, `main`, `label`) before adding a role to a `div`.
scope: stack
applies_to: [web]
tags: [accessibility, html]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
  - web/dialogs-hold-the-focus-and-give-it-back
enforced_by: []
status: draft
---

## Rule

Something the user presses is a `button`, something that goes to another address is an `a` with an
`href`, and the parts of the page are `header`, `nav`, `main` and `footer`. Add a role to a `div`
only when no element fits, and then add the keyboard behavior as well. When a page has more than one
`nav`, give each its own label.

## Why

A native element brings its role, focus and keys with it. A role on a `div` announces a button that
Enter and Space do not press.

## Further reading

- [W3C: Using ARIA](https://www.w3.org/TR/using-aria/): the first rule is to use a native element where one
  fits.
- [W3C: Read Me First](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/): a role is a promise that the
  keyboard behavior is there as well.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Always Use Semantic HTML First; Landmark Regions with aria-labelledby
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0005-accessibility-implementation.md
  locator: Semantic HTML
  origin: unknown
  backed_by: stated
```

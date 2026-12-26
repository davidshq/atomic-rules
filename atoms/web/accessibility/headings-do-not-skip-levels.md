---
number: 431
id: web/headings-do-not-skip-levels
title: Headings do not skip levels
kind: rule
summary: Give each view one main heading and nest the rest without gaps; choose the level by structure, and set the size with a style.
scope: stack
applies_to: [web]
tags: [accessibility, html]
params: {}
requires: []
conflicts: []
related:
  - web/the-page-title-names-the-view
  - web/native-elements-before-aria
enforced_by: []
status: draft
---

## Rule

A view has one `h1`, its title. A section inside it is an `h2`, a part of that an `h3`, and no level
is left out on the way down. Never pick a level because of its size: change the size with a class.

## Why

People who use a screen reader move through a page by its headings. A gap sounds like a section that
they missed.

## Further reading

- [W3C tutorial: Headings](https://www.w3.org/WAI/tutorials/page-structure/headings/): avoid skipping levels on
  the way down; closing several levels at once is fine.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Logical Levels; Typically One Main Title, No Skipped Levels
  origin: unknown
  backed_by: stated
```

---
number: 455
id: web/status-is-never-shown-by-color-alone
title: Status is never shown by color alone
kind: rule
summary: Every status, error or change of state also has a text label or an icon with a name, so it reads without color.
scope: stack
applies_to: [web]
tags: [accessibility, color]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
enforced_by: []
status: draft
---

## Rule

Whatever color says, a word says too: a status has its label, an invalid field has a message
connected to it with `aria-describedby`. Check a new view once in grayscale.

## Why

Some users cannot tell the colors apart, and a screen reader does not read them at all.

## Notes

The check in grayscale was added in extraction.

## Further reading

- [WCAG: Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html): color must not be the only sign.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/design-system/accessibility.md
  locator: Color and non-text cues; Forms and labels
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: WCAG AA Contrast Requirements
  origin: unknown
  backed_by: stated
```

---
id: web/new-ui-meets-wcag-aa
title: New UI meets WCAG AA and works by keyboard
kind: rule
summary: Every new piece of interface meets WCAG AA contrast, can be operated by keyboard alone, and gives icon-only controls an accessible label.
scope: stack
applies_to: [web]
tags: [accessibility, ui]
params: {}
requires: []
conflicts: []
related:
  - web/design-tokens-not-literals
enforced_by: []
status: draft
---

## Rule

New interface you add:

- meets WCAG AA contrast;
- can be reached and operated with the keyboard alone;
- gives every icon-only control an `aria-label`.

## Why

Accessibility is cheap to build in and expensive to retrofit, and agents produce icon buttons and
low-contrast hints readily. Stating a fixed bar turns "accessible" into something a reviewer can check.

## Notes

The source also keeps an automated accessibility smoke test on a dialog in its end-to-end suite.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: section 10 (server-rendered views first), fourth bullet
  origin: user
  backed_by: stated
```

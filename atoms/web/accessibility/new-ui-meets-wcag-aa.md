---
number: 439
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
enforced_by:
  - testing/axe-check-in-component-and-page-tests
status: draft
---

## Rule

New interface you add:

- meets WCAG AA contrast;
- can be reached and operated with the keyboard alone, with a visible focus indicator;
- gives every icon-only control an `aria-label`.

## Why

Accessibility is cheap to build in and expensive to retrofit, and agents produce icon buttons and
low-contrast hints readily. Stating a fixed bar turns "accessible" into something a reviewer can check.

## Seen in practice

On a second source's dark dashboard, the muted gray and red text colors failed AA contrast,
and lighter shades replaced them.

## Notes

The source also keeps an automated accessibility smoke test on a dialog in its end-to-end suite.

## Further reading

- [WCAG: Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html): 4.5:1 for text,
  3:1 for large text.
- [WCAG: Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html): why the keyboard focus
  must be visible.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: section 10 (server-rendered views first), fourth bullet
  origin: user
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/accessibility-standards.mdc
  locator: Core principles; Keyboard navigation; Color contrast
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Dashboard - WCAG AA color contrast and focus visibility
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/design-system/accessibility.md
  locator: Color and non-text cues; Focus visible; Verification checklist
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Icon Buttons Must Have Accessible Names; Visible Focus on All Interactive Elements; WCAG AA Contrast Requirements
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0005-accessibility-implementation.md
  locator: Keyboard Navigation; Focus Indicators
  origin: unknown
  backed_by: stated
```

---
id: web/dialogs-hold-the-focus-and-give-it-back
title: Dialogs hold the focus and give it back
kind: rule
summary: A modal dialog moves focus into itself, keeps Tab inside, closes on Escape, and returns focus to the control that opened it.
scope: stack
applies_to: [web]
tags: [accessibility, keyboard]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
enforced_by: []
status: draft
---

## Rule

Every modal dialog, through one shared component:

- has `role="dialog"`, `aria-modal="true"` and a name;
- moves the focus into itself when it opens;
- keeps Tab and Shift+Tab inside while it is open;
- closes on Escape;
- returns the focus to the control that opened it.

## Why

Without this, a keyboard or screen reader user stays in the page behind the dialog, or is sent back
to the top of the page after closing it.

## Notes

Returning the focus is in the accessibility guidelines for dialogs; it was added in extraction.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/design-system/accessibility.md
  locator: Modals and dialogs (2.4.3)
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Trap Focus and Return Focus
  origin: unknown
  backed_by: stated
```

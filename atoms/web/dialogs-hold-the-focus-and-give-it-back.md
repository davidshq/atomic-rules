---
number: 423
id: web/dialogs-hold-the-focus-and-give-it-back
title: Dialogs trap the focus and give it back
kind: rule
summary: A modal dialog moves focus into itself, keeps Tab inside, closes on Escape, and returns focus to the control that opened it.
scope: stack
applies_to: [web]
tags: [accessibility, keyboard, focus-trap]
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

Use the project's dialog library or shared component if it has one, and check that it does all of this;
an established library such as Radix does. If there is none yet, start from the native `dialog` element,
opened with `showModal()`: the browser supplies everything in the list except the name. Write the focus
handling by hand only when neither fits.

## Why

Without this, a keyboard or screen reader user stays in the page behind the dialog, or is sent back
to the top of the page after closing it.

## Notes

Returning the focus is in the accessibility guidelines for dialogs; it was added in extraction.

Added in review (2026-12-23), not in the source: what to build the dialog on.

## Further reading

- [W3C: Dialog (Modal) Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/): the keys, the focus and
  the attributes, and when the focus goes somewhere other than the control that opened it.
- [MDN: showModal()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/showModal): the browser
  makes the rest of the page inert by itself.
- [Radix: Dialog](https://www.radix-ui.com/primitives/docs/components/dialog): it traps the focus, closes on
  Escape, and announces the title.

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

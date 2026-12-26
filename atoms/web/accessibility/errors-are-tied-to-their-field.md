---
number: 425
id: web/errors-are-tied-to-their-field
title: Errors are tied to their field
kind: rule
summary: Connect a field's error message with `aria-describedby`, set `aria-invalid` on the field, and announce an error that appears after an action.
scope: stack
applies_to: [web]
tags: [accessibility, forms]
params: {}
requires: []
conflicts: []
related:
  - web/ids-are-unique-per-instance
  - web/status-messages-are-announced
  - web/status-is-never-shown-by-color-alone
enforced_by: []
status: draft
---

## Rule

When a field is invalid, set `aria-invalid="true"` on it and point its `aria-describedby` at the
`id` of the message. Remove both when the error is gone. A message that appears after a submit gets
`role="alert"`. Do this once, in the shared field component.

## Why

A message beside the field is connected to it only for someone who sees both. A screen reader
otherwise reads the field and says nothing about the error.

## Further reading

- [WCAG technique ARIA21](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA21): marking a field that failed
  validation with `aria-invalid`.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Form Error Handling with ARIA
  origin: unknown
  backed_by: stated
```

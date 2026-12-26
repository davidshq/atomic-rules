---
number: 456
id: web/status-messages-are-announced
title: Status messages are announced
kind: rule
summary: Put loading, saved and result-count messages in a `role="status"` region and urgent errors in `role="alert"`, so that a screen reader says them.
scope: stack
applies_to: [web]
tags: [accessibility, loading]
params: {}
requires: []
conflicts: []
related:
  - web/errors-are-tied-to-their-field
  - web/new-ui-meets-wcag-aa
enforced_by: []
status: draft
---

## Rule

When the page changes without a reload, the change is also available as text in a live region:

- `role="status"` for progress and results: "Loading", "Saved", "12 results";
- `role="alert"` for an error that needs attention now, and for nothing else.

A spinner alone is not enough: hide it with `aria-hidden` and put a text beside it, visible or for
screen readers only. Keep the region in the page and change its text.

## Why

A spinner or a small notice is only visual. Someone who cannot see it does not know whether the
click did anything.

## Notes

Keeping the region in the page was added in extraction: several screen readers do not announce a
region that is inserted together with its text.

## Further reading

- [WCAG: Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html): which changes must be announced.
- [MDN: live regions](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions): set up the region first, then change its
  text.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Loading States Need Screen Reader Announcements
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0005-accessibility-implementation.md
  locator: Screen Reader Support
  origin: unknown
  backed_by: stated
```

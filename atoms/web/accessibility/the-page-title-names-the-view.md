---
number: 458
id: web/the-page-title-names-the-view
title: The page title names the view
kind: rule
summary: Each route sets the document title to its own name followed by the product's, matching the visible heading.
scope: stack
applies_to: [web]
tags: [accessibility, navigation]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
enforced_by: []
status: draft
---

## Rule

Every route sets `document.title` to `<view> - <product>`, through one helper. The first part
matches the main heading on the page.

In an app without page loads, also tell screen readers that the view changed: move the focus to the main
heading, or put the title into a live region. Some frameworks, such as Next.js, already do this.

## Why

In an app without page loads the title stays the same unless code changes it. Tabs, history and
bookmarks then all have one name. A new title alone is not announced either.

## Notes

Corrected in review (2026-12-23): the source implies that the title is enough for a screen reader. The
step that announces the view was added.

## Further reading

- [WCAG: Page Titled](https://www.w3.org/WAI/WCAG22/Understanding/page-titled.html): what a title does for the user.
- [React Router: Accessibility](https://reactrouter.com/how-to/accessibility): moving the focus and announcing
  the change when the route changes.
- [Next.js: Accessibility](https://nextjs.org/docs/architecture/accessibility): its route announcer reads the
  title of the new view.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/design-system/accessibility.md
  locator: Document defaults
  origin: unknown
  backed_by: stated
```

---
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

## Why

In an app without page loads the title stays the same unless code changes it. Tabs, history and
bookmarks then all have one name, and a screen reader does not announce the new view.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/design-system/accessibility.md
  locator: Document defaults
  origin: unknown
  backed_by: stated
```

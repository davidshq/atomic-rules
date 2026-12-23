---
id: web/outside-links-and-images-do-not-leak-the-page
title: Outside links and images do not leak the page
kind: rule
summary: Give links users add `rel="noopener noreferrer"`, and load images from other sites with `referrerPolicy="no-referrer"`.
scope: stack
applies_to: [web]
tags: [privacy, security]
params: {}
requires: []
conflicts: []
related:
  - web/check-a-links-protocol-before-rendering-it
enforced_by: []
status: draft
---

## Rule

A link to an address a user entered has `rel="noopener noreferrer"`. An image from another site has
`referrerPolicy="no-referrer"`. Set both in the one component that renders such links and images.

## Why

The other site otherwise learns from the referrer which page the reader came from. An image tells it
without a click, as soon as the page is shown.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/security-input-xss.md
  locator: 'Default web client: XSS-safe rendering, items 5 and 6'
  origin: unknown
  backed_by: stated
```

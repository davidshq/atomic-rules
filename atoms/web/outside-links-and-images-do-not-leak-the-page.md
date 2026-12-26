---
number: 445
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

The other site otherwise learns from the referrer where the reader came from: by default the site's
address, and the full page address if the site sets a looser referrer policy or the browser is old. An
image tells it without a click, as soon as the page is shown.

## Notes

Corrected in review (2026-12-23): the Why said that the other site always learns the page.

## Further reading

- [MDN: Referrer-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy):
  what each policy sends; by default another site gets the origin only.
- [MDN: noreferrer](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/noreferrer): it
  leaves the referrer out, and acts as `noopener` as well.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/security-input-xss.md
  locator: 'Default web client: XSS-safe rendering, items 5 and 6'
  origin: unknown
  backed_by: stated
```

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

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/new-tab/references/rule.md#L55)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/react/security.md#L64) (part)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/mcp-server-dev/skills/build-mcp-app/references/iframe-sandbox.md#L120) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/security-input-xss.md
  locator: 'Default web client: XSS-safe rendering, items 5 and 6'
  origin: unknown
  backed_by: stated
```

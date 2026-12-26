---
number: 417
id: web/check-a-links-protocol-before-rendering-it
title: Check a link's protocol before rendering it
kind: rule
summary: Pass any URL from the database or a user through a helper that allows only http and https before it becomes an `href`; otherwise render no link.
scope: stack
applies_to: [web]
tags: [security, urls, validation]
params: {}
requires: []
conflicts: []
related:
  - code/validate-at-the-boundary
enforced_by: []
status: draft
---

## Rule

Before a URL that came from a user, the database or an outside service becomes an `href`, pass it
through one helper that parses it and returns it only if the protocol is `http:` or `https:`. If the
helper returns nothing, render the text without a link.

## Why

A `javascript:` address in an `href` runs as code when it is clicked. Frameworks escape text, but
escaping does not change what the address does.

## Notes

An allowlist that needs `mailto:` or `tel:` can add them.

## Further reading

- [OWASP: Cross Site Scripting Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html):
  React 19 blocks `javascript:` addresses, but that does not replace the app's own check.
- [MDN: javascript: URLs](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/javascript): what
  the browser does with such an address.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/rails-security/SKILL.md#L256)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: URL Protocol Validation for href (XSS Prevention)
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/security-input-xss.md
  locator: 'Default web client: XSS-safe rendering, item 4'
  origin: unknown
  backed_by: stated
```

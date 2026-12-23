---
id: web/send-the-basic-security-headers
title: Send the basic security headers
kind: rule
summary: Every response of a site states that types are not guessed, who may frame it, what the referrer reveals, and where scripts may come from.
scope: stack
applies_to: [web]
tags: [headers, hosting]
params: {}
requires: []
conflicts: []
related:
  - web/never-put-untrusted-text-into-html
  - web/outside-links-and-images-do-not-leak-the-page
  - tooling/start-a-new-check-report-only
enforced_by: []
status: draft
---

## Rule

Configure the host or the server to send with every page:

- `X-Content-Type-Options: nosniff`;
- `Referrer-Policy: strict-origin-when-cross-origin`, or stricter;
- `Content-Security-Policy`, listing where scripts, styles, images and connections may come from,
  with `frame-ancestors` for who may embed the page and `base-uri 'self'`.

Start the policy as `Content-Security-Policy-Report-Only`, look at what it reports, then enforce it.
When the app starts to use a new outside service, add it to the policy in the same change.

## Why

These headers limit what an injected script or a hostile page can do after another defense has
failed. They live in one file, and nobody notices when they are missing.

## Notes

The source also sends `X-XSS-Protection`. It is left out here: browsers have removed the filter it
controlled. Added here, not in the source: the report-only start.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/skills/deployment/SKILL.md
  locator: Security Headers
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: netlify.toml
  locator: headers for "/*"
  origin: unknown
  backed_by: stated
```

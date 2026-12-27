---
number: 453
id: web/send-the-basic-security-headers
title: Send the basic security headers
kind: rule
summary: Every response of a site requires HTTPS and states that types are not guessed, who may frame it, what the referrer reveals, and where scripts may come from.
scope: stack
applies_to: [web]
tags: [headers, hosting]
params: {}
requires: []
conflicts: []
related:
  - web/prevent-xss
  - web/outside-links-and-images-do-not-leak-the-page
  - tooling/start-a-new-check-report-only
enforced_by: []
status: draft
---

## Rule

Configure the host or the server to send with every page:

- `X-Content-Type-Options: nosniff`;
- `Referrer-Policy: strict-origin-when-cross-origin`, or stricter;
- `Strict-Transport-Security`, once every page works over HTTPS. Start with a short `max-age`; browsers
  remember it, so a mistake lasts that long. Add `includeSubDomains` only if all subdomains use HTTPS;
- `Content-Security-Policy`, listing where scripts, styles, images and connections may come from,
  with `frame-ancestors` for who may embed the page and `base-uri 'self'`.
  For scripts, prefer a nonce or a hash over a list of hosts, and never allow
  `'unsafe-inline'` without one: beside a nonce or a hash, only very old browsers obey it.

Start the policy as `Content-Security-Policy-Report-Only`, look at what it reports, then enforce it.
When the app starts to use a new outside service, add it to the policy in the same change.

## Why

These headers limit what an injected script or a hostile page can do after another defense has
failed. They live in one file, and nobody notices when they are missing.

## Notes

The source also sends `X-XSS-Protection`. It is left out here: browsers have removed the filter it
controlled. Added here, not in the source: the report-only start.

Added in review (2026-12-23), not in the source: `Strict-Transport-Security`, and the nonce or hash for
scripts.

## Further reading

- [OWASP: HTTP Headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html): each
  header, with the recommended value.
- [MDN: Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP): how to write and test a policy; it recommends nonces for
  scripts.
- [web.dev: strict CSP](https://web.dev/articles/strict-csp): why lists of allowed hosts can usually be
  bypassed.
- [OWASP: HTTP Strict Transport Security](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html):
  what the header protects against, with examples.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/security-and-hardening/SKILL.md#L51)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/deployment-patterns/SKILL.md#L422)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/hsts/SKILL.md#L31) (part)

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

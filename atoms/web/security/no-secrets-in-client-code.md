---
number: 527
id: web/no-secrets-in-client-code
title: No secret key in client code
kind: rule
summary: Never put a secret key in a browser bundle, an app or an extension; the call that needs it goes through the server.
scope: stack
applies_to: [web, browser-extension]
tags: [secrets, security]
params: {}
requires: []
conflicts: []
related:
  - supabase/service-key-stays-on-the-server
  - safety/no-secrets-get-committed
  - web/never-trust-the-client
enforced_by: []
status: draft
---

## Rule

Put no secret key in anything that is sent to a client: a browser bundle, an app, an extension. The call
that needs the key goes through your server. Only a key that its provider means to be public may ship.

Some build tools copy every variable with a certain prefix into the bundle (`NEXT_PUBLIC_`, `VITE_`).
Never give a secret such a name.

## Why

Anyone can read what a client receives, and minifying or encoding it does not hide a key. Whoever
finds the key can do everything that it allows.

## Notes

The sources are about the Supabase service key. The general form and the build prefixes were added in
review (2026-12-27).

## Further reading

- [Vite: env variables and modes](https://vite.dev/guide/env-and-mode): variables with the `VITE_` prefix end up in
  the client bundle, so they should hold nothing sensitive.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/leaked-secrets/SKILL.md#L15):
  "An API key embedded in client-side JavaScript gives anyone with a browser devtools tab full access"

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/SUPABASE_BEST_PRACTICES.md
  locator: API Keys — Publishable vs Secret
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Admin Operations Require Service Role
  origin: unknown
  backed_by: stated
```

---
number: 264
id: supabase/the-service-key-never-reaches-a-client
title: The service key never reaches a client
kind: rule
summary: Ship only the publishable key in a browser, app or extension; the service key passes every access rule and stays on the server.
scope: stack
applies_to: [supabase]
tags: [secrets, authorization]
params: {}
requires: []
conflicts: []
related:
  - supabase/row-level-security-on-every-exposed-table
  - safety/no-secrets-get-committed
enforced_by: []
status: draft
---

## Rule

- Client code holds only the publishable key (`sb_publishable_...`, formerly `anon`). A secret key
  (`sb_secret_...`, formerly `service_role`) exists only on a server, and never in a bundle, a repo or a
  setup guide for users.
- Do not try to hide the publishable key. Anybody can read it from the client, and that is expected:
  the row level security rules are the protection.

## Why

The service key skips all row level security. Whoever finds it in a bundle can read and change every
row. Effort spent on hiding the publishable key gives a false sense of safety.

## Notes

Added in review (2026-12-23), not in the source: the new key names. Supabase says that it deprecates the
`anon` and `service_role` keys in early 2027.

## Further reading

- [Supabase, API keys](https://supabase.com/docs/guides/api/api-keys): which key may be public, and that a secret key bypasses row
  level security.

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

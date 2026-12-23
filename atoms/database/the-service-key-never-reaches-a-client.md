---
id: database/the-service-key-never-reaches-a-client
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
  - database/row-level-security-on-every-exposed-table
  - safety/no-secrets-get-committed
enforced_by: []
status: draft
---

## Rule

- Client code holds only the publishable (`anon`) key. The secret `service_role` key exists only on
  a server, and never in a bundle, a repo or a setup guide for users.
- Do not try to hide the publishable key. Anybody can read it from the client, and that is expected:
  the row level security rules are the protection.

## Why

The service key skips all row level security. Whoever finds it in a bundle can read and change every
row. Effort spent on hiding the publishable key gives a false sense of safety.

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

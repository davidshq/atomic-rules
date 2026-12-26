---
number: 420
id: web/clear-stored-auth-on-sign-out
title: Clear stored auth state on sign-out and failed refresh
kind: rule
summary: If the app keeps its own copy of the session, remove it on sign-out, in a `finally`, and whenever a refresh returns no session.
scope: stack
applies_to: [web]
tags: [security, state, sessions]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

If the app stores session data anywhere of its own (a persisted store, a `localStorage` key), remove
it:

- on sign-out, in a `finally` block, so that it goes even when the network call fails;
- when a session refresh fails or returns no session;
- when the server answers that the session is no longer valid.

The auth library's own `signOut()` clears only its own storage. On startup, treat restored auth
state as unconfirmed: hold protected pages back until the server has confirmed the session.

## Why

A token left in storage after sign-out can be read by any script on the page, and can sign the next
person back in. Restored state that is trusted before it is checked shows protected pages to someone
whose session has ended.

## Seen in practice

A dashboard trusted the signed-in flag it had restored from storage. Users with an expired session
reached protected pages, where every request then failed.

## Further reading

- [OWASP: HTML5 Security](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html): one
  cross-site scripting hole gives away everything in local storage.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/kotlin/security.md#L68)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/data-minimisation/SKILL.md#L22) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/security-standards.mdc
  locator: Custom persistence and sign-out
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/security-local-standards.mdc
  locator: Auth persistence and sign-out
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: React Dashboard - Auth validation before protected content
  origin: unknown
  backed_by: incident
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Always Clear Custom Auth Storage on Sign-Out
  origin: unknown
  backed_by: stated
```

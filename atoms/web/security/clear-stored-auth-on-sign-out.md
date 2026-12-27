---
number: 420
id: web/clear-stored-auth-on-sign-out
title: Clear stored sign-in state on sign-out, and never trust it on load
kind: rule
summary: Remove the app's own copy of the session on sign-out and failed refresh; never save signed-in or admin flags, and confirm the session on each load.
scope: stack
applies_to: [web]
tags: [security, state, sessions, auth]
params: {}
requires: []
conflicts: []
related:
  - supabase/ask-the-server-who-the-user-is-before-sensitive-work
  - code/validate-at-the-boundary
  - web/a-route-guard-waits-for-the-sign-in-check
enforced_by: []
status: draft
---

## Rule

If the app stores session data anywhere of its own (a persisted store, a `localStorage` key), remove
it:

- on sign-out, in a `finally` block, so that it goes even when the network call fails;
- when a session refresh fails or returns no session;
- when the server answers that the session is no longer valid.

The auth library's own `signOut()` clears only its own storage.

On startup, treat restored auth state as unconfirmed: hold protected pages back until the server has
confirmed the session.

- If a store saves itself to browser storage, exclude the fields that say who the user is and what they
  may do (`isAuthenticated`, `isAdmin`), and `isLoading`.
- On every load, the permissions start as "no" and the sign-in check starts as "still checking", so
  `isLoading` starts as true. If it started as false, a page guard would take a signed-in user for a
  signed-out one and redirect them. All of them get their real value when the session check has answered.
  If the check fails, stop loading and treat the user as signed out.
- When a stored session is read, check its expiry as well as its shape, and treat an expired one as no
  session. Compare in the same unit: many tokens give seconds, while the clock in JavaScript gives
  milliseconds.

## Why

A token left in storage after sign-out can be read by any script on the page, and can sign the next
person back in. Restored state that is trusted before it is checked shows protected pages to someone
whose session has ended, or admin pages to someone whose rights were withdrawn yesterday.

## Seen in practice

A dashboard trusted the signed-in flag it had restored from storage. Users with an expired session
reached protected pages, where every request then failed.

## Notes

Merged in review (2026-12-26): `web/never-restore-permissions-from-storage` was folded into this
atom.

Corrected in review (2026-12-26): that atom had `isLoading` start as "no" as well, which contradicted
`web/a-route-guard-waits-for-the-sign-in-check`.

## Further reading

- [OWASP: HTML5 Security](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html): one
  cross-site scripting hole gives away everything in local storage.
- [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519): the times in a JSON Web Token are in seconds.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/kotlin/security.md#L68)
- [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/blob/ff8913ca900023b4b50b7d0db54fb9c321d7d29f/skills/security-audit/CLIENT-SIDE.md#L55) (part)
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
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/REACT_BEST_PRACTICES.md
  locator: Exclude Sensitive Auth Fields from Persistence Hydration
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Validate Session Expiration in Type Guards
  origin: unknown
  backed_by: stated
```

---
number: 437
id: web/never-restore-permissions-from-storage
title: Never restore permissions from storage
kind: rule
summary: Leave signed-in, admin and loading flags out of the state saved in the browser; they start as "no" and are set after the session check.
scope: stack
applies_to: [web]
tags: [auth, state]
params: {}
requires: []
conflicts: []
related:
  - supabase/ask-the-server-who-the-user-is-before-sensitive-work
  - web/clear-stored-auth-on-sign-out
  - code/validate-at-the-boundary
enforced_by: []
status: draft
---

## Rule

If a store saves itself to browser storage, exclude the fields that say who the user is and what
they may do (`isAuthenticated`, `isAdmin`), and `isLoading`. They start with the safe value on every
load, and get their real value when the session check has answered.

When a stored session is read, check its expiry as well as its shape, and treat an expired one as no
session. Compare in the same unit: many tokens give seconds, while the clock in JavaScript gives
milliseconds.

## Why

A restored flag shows the admin pages to someone whose rights were withdrawn yesterday, until the
check answers, or for good if it fails.

## Further reading

- [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519): the times in a JSON Web Token are in seconds.

## In other rule sets

- [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/blob/ff8913ca900023b4b50b7d0db54fb9c321d7d29f/skills/security-audit/CLIENT-SIDE.md#L55) (part)

## Sources

```yaml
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

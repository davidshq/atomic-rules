---
id: web/a-route-guard-waits-for-the-sign-in-check
title: A route guard waits for the sign-in check
kind: rule
summary: 'A protected page has three states: checking, signed in, signed out; show a loading state while checking, and redirect only once the answer is known.'
scope: stack
applies_to: [web]
tags: [auth, routing]
params: {}
requires: []
conflicts: []
related:
  - web/the-server-enforces-what-the-interface-hides
  - web/never-restore-permissions-from-storage
  - web/list-state-survives-the-detail-page
  - supabase/ask-the-server-who-the-user-is-before-sensitive-work
enforced_by: []
status: draft
---

## Rule

The code that protects a page tells three states apart: still checking, signed in, and signed out.

- While checking, show a loading state. Render neither the page nor a redirect.
- When signed out, redirect, and replace the history entry instead of adding one, so that Back does
  not lead to the guarded page and straight out again.
- Check a role, such as administrator, separately, after the sign-in is known.

Put the guard in one component or layout, not in each page.

## Why

On a reload the session takes a moment to restore. A guard that knows only "user" or "no user" sees
no user in that moment, and sends a signed-in person to the start page.

## Notes

The guard is for convenience only; the server must refuse the data in any case.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/react-standards.mdc
  locator: Protected Route Patterns
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/security-local-standards.mdc
  locator: Protected routes
  origin: unknown
  backed_by: stated
```

---
id: web/ask-the-server-who-the-user-is-before-sensitive-work
title: Ask the server who the user is before sensitive work
kind: rule
summary: Use the locally stored session only to show the interface; before a sensitive action, have the auth server confirm the user.
scope: stack
applies_to: [supabase, web]
tags: [authentication, sessions]
params: {}
requires: []
conflicts: []
related:
  - web/clear-stored-auth-on-sign-out
  - database/never-authorize-from-data-the-user-can-edit
enforced_by: []
status: draft
---

## Rule

A session read from local storage is good for drawing the page quickly. Before a sensitive action,
ask the auth server (`getUser()` in Supabase, not `getSession()`), and act on its answer.

## Why

Nobody has checked the stored session. It may have expired or been changed, or belong to a user who
has been removed since.

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/SUPABASE_BEST_PRACTICES.md
  locator: Session Lifecycle
  origin: unknown
  backed_by: stated
```

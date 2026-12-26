---
number: 258
id: supabase/ask-the-server-who-the-user-is-before-sensitive-work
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
  - supabase/never-authorize-from-data-the-user-can-edit
enforced_by: []
status: draft
---

## Rule

A session read from local storage is good for drawing the page quickly. Before a sensitive action,
ask the auth server (`getUser()` in Supabase, not `getSession()`), and act on its answer.

For ordinary checks, such as protecting a page on the server, verifying the token's signature is enough
(`getClaims()` in Supabase). That proves the token is genuine and has not expired, but not that the user
still exists or is still signed in.

## Why

Nobody has checked the stored session. It may have expired or been changed, or belong to a user who
has been removed since.

## Notes

Added in review (2026-12-23), not in the source: `getClaims()` and when it is enough.

## Further reading

- [Supabase: getUser](https://supabase.com/docs/reference/javascript/auth-getuser): it asks the auth server, so
  the answer can be used to decide what a user may do.
- [Supabase: getClaims](https://supabase.com/docs/reference/javascript/auth-getclaims): it verifies the token
  locally if the project uses asymmetric signing keys, and asks the server otherwise.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/react-reviewer.md#L80) (part)

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/SUPABASE_BEST_PRACTICES.md
  locator: Session Lifecycle
  origin: unknown
  backed_by: stated
```

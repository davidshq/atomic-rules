---
number: 261
id: supabase/never-authorize-from-data-the-user-can-edit
title: Never authorize from data the user can edit
kind: rule
summary: Access rules read roles from server-controlled data such as `app_metadata` or a table, never from `user_metadata`, which users can change.
scope: stack
applies_to: [supabase, postgres]
tags: [authorization, row-level-security]
params: {}
requires: []
conflicts: []
related:
  - supabase/row-level-security-on-every-exposed-table
  - database/find-every-function-that-checks-a-rule
enforced_by: []
status: draft
---

## Rule

A policy or a function that decides on access takes the role, the plan or the organization from a
table that users cannot write to, or from `app_metadata`. It never uses `user_metadata` or a field
of the user's own profile row.

A role in `app_metadata` is read from the user's token, so a change takes effect only when the token is
refreshed, by default within an hour. Where a right must end at once, look it up in a table.

## Why

Users can change their own `user_metadata` with a normal client call. A rule that trusts it lets
anyone make themselves an administrator.

## Notes

Added in review (2026-12-23), not in the source: the delay before a change to `app_metadata` takes effect.

## Further reading

- [Supabase, Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security): which metadata a user can
  change, and that a change shows only after the token is refreshed.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/security-review/SKILL.md#L230)

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/SUPABASE_BEST_PRACTICES.md
  locator: Row Level Security (RLS), Notes
  origin: unknown
  backed_by: stated
```

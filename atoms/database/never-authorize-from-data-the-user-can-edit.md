---
id: database/never-authorize-from-data-the-user-can-edit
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
  - database/row-level-security-on-every-exposed-table
  - database/find-every-function-that-checks-a-rule
enforced_by: []
status: draft
---

## Rule

A policy or a function that decides on access takes the role, the plan or the organization from a
table that users cannot write to, or from `app_metadata`. It never uses `user_metadata` or a field
of the user's own profile row.

## Why

Users can change their own `user_metadata` with a normal client call. A rule that trusts it lets
anyone make themselves an administrator.

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/SUPABASE_BEST_PRACTICES.md
  locator: Row Level Security (RLS), Notes
  origin: unknown
  backed_by: stated
```

---
id: database/row-level-security-on-every-exposed-table
title: Row-level security on every exposed table
kind: rule
summary: Turn on row-level security for each table in a schema the API exposes, in the migration that creates it, and test its policies as each kind of user.
scope: stack
applies_to: [supabase]
tags: [security, postgres, permissions]
params: {}
requires: []
conflicts: []
related:
  - database/fast-row-level-security-policies
enforced_by: []
status: draft
---

## Rule

- Every table in a schema that the API exposes has row-level security turned on, in the same
  migration that creates the table. There are no exceptions for tables that "hold nothing
  sensitive".
- File storage needs policies too: a new bucket has none, so uploads fail until a migration adds them.
- Test each policy as an anonymous user, as the owner and as another signed-in user.
- Never use the service-role key in code that reaches the browser.
- Filter in the query as well (`.eq("user_id", ...)`). The policy is the protection; the filter
  makes the intent plain and the query fast.

## Why

The browser holds a public key that can call the API directly. A table without row-level security is
readable and writable by anyone who copies that key out of the page, whatever the interface allows.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/supabase-standards.mdc
  locator: Row Level Security (RLS); Security Best Practices
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/SUPABASE_BEST_PRACTICES.md
  locator: Row Level Security (RLS)
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Storage RLS for avatars (`user-content`)
  origin: unknown
  backed_by: stated
```

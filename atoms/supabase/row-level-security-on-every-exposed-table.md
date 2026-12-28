---
number: 263
id: supabase/row-level-security-on-every-exposed-table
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
  - supabase/fast-rls-policies
  - supabase/service-key-stays-on-the-server
enforced_by: []
status: draft
---

## Rule

- Every table in a schema that the API exposes has row-level security turned on, in the same
  migration that creates the table. There are no exceptions for tables that "hold nothing
  sensitive".
- A view passes over the policies of its tables, because it reads them with the rights of the view's
  owner. Create it `WITH (security_invoker = true)` (PostgreSQL 15 and later), or keep it out of the
  exposed schemas.
- File storage needs policies too: a new bucket has none, so uploads fail until a migration adds them.
- Test each policy as an anonymous user, as the owner and as another signed-in user.
- Never use a secret key (`sb_secret_...`, formerly `service_role`) in code that reaches the browser.
- Filter in the query as well (`.eq("user_id", ...)`). The policy is the protection; the filter
  makes the intent plain and the query fast.

## Why

The browser holds a public key that can call the API directly. A table without row-level security is
readable and writable by anyone who copies that key out of the page, whatever the interface allows.

## Notes

Added in review (2026-12-23), not in the source: the new key name, and the bullet on views. In
PostgreSQL 18 a plain view returned every row of a table whose policy allowed half of them.

## Further reading

- [Supabase, Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security): enable it on every
  table in an exposed schema, and why views pass over it by default.
- [PostgreSQL, CREATE VIEW](https://www.postgresql.org/docs/current/sql-createview.html): what `security_invoker` changes.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/database-reviewer.md#L25) (part): "Implement Row Level Security, least privilege access"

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

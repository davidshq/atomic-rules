---
number: 186
id: postgres/grants-in-the-migration
title: Grant access in the migration itself
kind: rule
summary: A migration that creates a table states who may read and write it with explicit grants, and never relies on the database's default privileges.
scope: stack
applies_to: [postgres]
tags: [permissions, migrations]
params: {}
requires: []
conflicts: []
related:
  - supabase/row-level-security-on-every-exposed-table
  - postgres/limit-columns-per-role
  - skills/write-migration
  - tooling/forward-only-gate-from-a-watermark
enforced_by: []
status: draft
---

## Rule

In the migration that creates a table, write the `GRANT` statements for each role that uses it. If
no client role may touch the table, say so in a comment, so that the missing grant reads as a
decision.

A new function is the other way round: PostgreSQL lets every role execute it by default. For one
that runs with its owner's rights (`SECURITY DEFINER`), revoke that from `PUBLIC` in the same
migration, and by name from each role that default privileges grant it to (`anon` and `authenticated` in
Supabase), then grant it to the roles that need it.

A check over new migrations can enforce both.

## Why

Default privileges belong to the database, not to the migration. The same file then makes an
accessible table on one server and a refused one on another, and the difference shows up first in
production.

## Seen in practice

A hosting service announced that it would revoke its default grants on existing projects from a
certain date. From then on, a migration without grants would pass locally and in CI, where the
defaults still existed, and fail in production only.

## Notes

Corrected in review (2026-12-23): the rule revoked from `PUBLIC` only. In PostgreSQL 18, a role that
default privileges had granted the function to could still run it after that.

## Further reading

- [PostgreSQL, privileges](https://www.postgresql.org/docs/current/ddl-priv.html): which privileges `PUBLIC` gets by default: `EXECUTE` on
  functions, nothing on tables.
- [Supabase, database functions](https://supabase.com/docs/guides/database/functions): revoke from `public` and also from the role
  being restricted.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/security-review/SKILL.md#L227) (part): "REVOKE INSERT ON TABLE users FROM PUBLIC, anon, authenticated;"

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/supabase-migration/SKILL.md
  locator: 2. Write SQL in `supabase/migrations/`, "Every new `public` table"; SECURITY DEFINER RPCs, RPC checklist
  origin: unknown
  backed_by: stated
```

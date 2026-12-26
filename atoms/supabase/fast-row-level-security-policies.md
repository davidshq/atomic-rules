---
number: 260
id: supabase/fast-row-level-security-policies
title: Write row-level security policies that stay fast
kind: rule
summary: Index the columns policies use, wrap `auth.uid()` in a select, and move a check over three or more tables into a security definer function.
scope: stack
applies_to: [supabase, postgres]
tags: [performance, security, functions]
params: {}
requires: []
conflicts: []
related:
  - supabase/row-level-security-on-every-exposed-table
enforced_by: []
status: draft
---

## Rule

- Put an index on every column that a policy compares.
- Write `(select auth.uid()) = user_id`, not `auth.uid() = user_id`, so that the function is
  evaluated once per query and not once per row.
- Start with a simple inline policy. Move the check into a security definer function when it joins
  three or more tables, or when measurements show that the policy is slow. Set the function's
  `search_path` in its definition, and create it in a schema that the API does not expose: in an exposed
  one, a client can call it directly, with its owner's rights.

## Why

A policy runs for the rows of every query on its table. A form that costs nothing on a test table
with ten rows can make each request slow on a table with a million.

## Notes

The source gives 50 to 100 ms as the point at which to optimize. The sentence on `search_path` was
added here; see `postgres/set-function-options-in-the-definition`.

Added in review (2026-12-23), not in the source: keeping the function out of an exposed schema.

## Further reading

- [Supabase, Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security): indexes for policies,
  wrapping functions in a select, and where not to create a security definer function.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/database-reviewer.md#L78)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/supabase-standards.mdc
  locator: RLS performance; When to use security definer functions
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/SUPABASE_BEST_PRACTICES.md
  locator: Row Level Security (RLS), Notes, first and third bullets
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Optimize RLS Policies for Query Plan Caching
  origin: unknown
  backed_by: stated
```

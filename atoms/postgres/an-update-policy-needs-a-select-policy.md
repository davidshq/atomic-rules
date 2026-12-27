---
number: 182
id: postgres/an-update-policy-needs-a-select-policy
title: An update policy needs a select policy
kind: rule
summary: A table whose users may update rows also needs a select policy for those rows; without it an update changes nothing and reports no error.
scope: stack
applies_to: [supabase, postgres]
tags: [row-level-security, silent-failure]
params: {}
requires: []
conflicts: []
related:
  - supabase/row-level-security-on-every-exposed-table
enforced_by: []
status: draft
---

## Rule

When you write an `UPDATE` or `DELETE` policy, write the `SELECT` policy for the same rows as well.
Give an update policy both `USING` and `WITH CHECK`. In the client, treat an update that changed
zero rows as a failure where one row was expected.

## Why

To find the rows to change, the database must be allowed to read them. Without a select policy it
finds none, and an update of zero rows counts as a success.

## Notes

The advice for the client was added in extraction.

## Further reading

- [PostgreSQL, CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html): an update or delete that reads columns, for
  example in its `WHERE`, also needs the row to pass a select policy.

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/SUPABASE_BEST_PRACTICES.md
  locator: Row Level Security (RLS), Notes
  origin: unknown
  backed_by: stated
```

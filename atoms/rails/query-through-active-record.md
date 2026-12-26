---
number: 198
id: rails/query-through-active-record
title: Let the database do the querying
kind: rule
summary: Query through associations and scopes, fetch related rows with one subquery instead of a loop, preload what views render, and keep fixed queries out of loops.
scope: stack
applies_to: [rails]
tags: [active-record, performance, n-plus-one]
params: {}
requires: []
conflicts: []
related:
  - code/reuse-the-helper-that-exists
enforced_by: []
status: draft
---

## Rule

- Query through associations: `where(owner: user).or(where(instance_wide: true))`, not hand-built SQL
  or Ruby filtering.
- Fetch related rows in one query with a subquery, not one query per record:
  `Comment.where(post_id: posts.select(:id))`.
- Use the model's existing scopes instead of loading records and filtering them with `select` or
  `partition`.
- Add `.includes(...)` for every association the view renders.
- A query that does not depend on the loop variable is memoized and kept out of the loop
  (`@admin_id ||= ...`).

## Why

Each of these is a way agents write code that works in a test with three rows and is slow with
thirty thousand: queries in loops, filtering in memory, and lazy loads in views (N+1 queries).

## Further reading

- [Rails Guides, Active Record queries](https://guides.rubyonrails.org/active_record_querying.html): the N + 1 queries problem, and
  `includes` as its solution.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: 2. Write queries as Active Record
  origin: user
  backed_by: stated
```

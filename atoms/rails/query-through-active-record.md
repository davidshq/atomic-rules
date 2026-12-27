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

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/performance-optimization/SKILL.md#L127)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/ruby-reviewer.md#L49)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/ruby.md#L24)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/performance-reviewer.md#L7) (part)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/plan-ceo-review/sections/review-sections.md#L953) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: 2. Write queries as Active Record
  origin: user
  backed_by: stated
```

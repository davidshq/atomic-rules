---
number: 196
id: rails/partials-declare-their-locals
title: Partials declare their locals
kind: rule
summary: New or substantially changed view partials declare strict locals and get every input from the caller; a partial touched for another task is converted too.
scope: stack
applies_to: [rails]
tags: [views, partials]
params: {}
requires: []
conflicts:
  - code/no-drip-conversions
related:
  - writing/smallest-diff-no-churn
  - rails/permitted-params-live-in-controllers
enforced_by: []
status: draft
---

## Rule

- A new or substantially changed ERB partial declares its inputs with a strict-locals magic comment
  (`<%# locals: (form:) %>`), and every caller passes them explicitly.
- When you change an existing partial for some other task, also replace its reads of instance
  variables and other ambient state with declared locals. Update every caller and keep the behavior
  the same.

## Why

A partial that reads instance variables depends on whichever controller rendered it, and it breaks
when rendered from anywhere else. Strict locals make the inputs a checked signature: a missing local
raises an error, and an unknown one is rejected.

## Notes

The second bullet deliberately converts code the task did not need to touch. It is a standing
exception to `writing/smallest-diff-no-churn` for this one migration. A project that adopts both
should keep the exception as narrow as this one: one known migration, not general tidying.

## Further reading

- [Rails Guides, Action View](https://guides.rubyonrails.org/action_view_overview.html): the section on strict locals.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: How does the Frontend work?, Partial inputs
  origin: unknown
  backed_by: stated
```

---
number: 199
id: rails/record-rules-are-model-validations
title: Rules about what a record may hold are model validations
kind: rule
summary: Put rules about valid data in the model, as validations, enums or concerns, so every save path obeys them; keep controllers thin.
scope: stack
applies_to: [rails]
tags: [validation, models, controllers]
params: {}
requires: []
conflicts: []
related:
  - rails/permitted-params-live-in-controllers
enforced_by: []
status: draft
---

## Rule

- A rule about what a record may hold is a model validation, so that every path that saves the record
  through the model obeys it: controllers, jobs, the console, imports.
- A rule shared by several models goes in a model concern.
- A fixed set of states is an `enum`.
- Prefer a design in which the invalid state cannot be saved to a controller check that guards
  against it.
- Back a rule that must never break (uniqueness, presence of a required reference) with a database
  constraint too: `update_columns`, `insert_all`, `update_all` and raw SQL skip validations, and a
  uniqueness validation races between two requests.

## Why

A check in one controller protects one route. The next route, the background job or the import that
saves the same record skips it, and the bad data gets in anyway.

## Notes

Added in review (2026-12-21), not in the source: the database constraint as a backstop.

## Further reading

- [Rails Guides, Active Record validations](https://guides.rubyonrails.org/active_record_validations.html): model validations
  compared with database constraints and controller checks.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: 3. Keep rules in the model and controllers thin
  origin: user
  backed_by: stated
```

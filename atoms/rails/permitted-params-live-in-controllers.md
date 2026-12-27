---
number: 197
id: rails/permitted-params-live-in-controllers
title: Permitted parameters belong to controllers
kind: rule
summary: Keep the list of permitted attributes in the controller with params.expect; share it between controllers through a controller concern, not a model constant.
scope: stack
applies_to: [rails]
tags: [controllers, strong-parameters]
params: {}
requires: []
conflicts: []
related:
  - rails/record-rules-are-model-validations
enforced_by: []
status: draft
---

## Rule

Keep the list of permitted attributes in the controller, written with `params.expect` (Rails 8 and later;
before that, `params.require(...).permit(...)`). When several controllers accept the same record, share
the list through a controller concern (for example `Things::ParameterFiltering#permitted_thing_params`),
not a `PERMITTED_PARAMS` constant on the model.

## Why

What a request may set is a question about the request, which is the controller's concern. A constant
on the model mixes request handling into the data layer, and invites every controller to accept the
same fields whether or not it should.

## Notes

Added in review (2026-12-21), not in the source: the fallback for Rails before 8.

## Further reading

- [Rails Guides, Action Controller](https://guides.rubyonrails.org/action_controller_overview.html): `params.expect` as a safe way
  to require and permit parameters, shown in a private controller method.

## In other rule sets

- [palkan/layered-rails-skills](https://github.com/palkan/layered-rails-skills/blob/8fb4b26b674dc01612d582f0328bc6cf9bb0ce85/layered-rails/skills/layered-rails/workflows/review.md#L83)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.kiro/steering/ruby-patterns.md#L28) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: 4. Permitted params belong to controllers
  origin: user
  backed_by: stated
```

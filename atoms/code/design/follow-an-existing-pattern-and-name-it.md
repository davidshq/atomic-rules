---
number: 44
id: code/follow-an-existing-pattern-and-name-it
title: Follow an existing pattern, and name it
kind: rule
summary: Build new code in the shape of code the project already has, and name the file or class being followed; propose a new pattern only when none fits.
scope: universal
applies_to: []
tags: [consistency, design, style]
params: {}
requires: []
conflicts: []
related:
  - code/reuse-existing-helpers
  - meta/each-style-rule-names-an-example
  - code/style-from-config-then-guidelines-then-code
  - workflow/preserve-behavior
enforced_by: []
status: draft
---

## Rule

Before introducing a structure, find where the project already solves a similar problem, and follow
that shape. If it solves it in more than one way, follow the newest or the one its docs recommend, not
one marked deprecated or being migrated away from; if you cannot tell, ask. In a design or a summary
of the change, name the file or class you followed. Introduce a new pattern only when none fits, and
say why.

Follow the shape, not a fault in it. If the code you follow has a bug or a security hole, do not copy it:
write the new code correctly, and tell the user where the old code has the problem. Do not fix the old code
unless they ask.

## Why

Naming the model makes the choice checkable: the reviewer can open it and see whether the new code
really matches. A codebase where each change brings its own pattern ends up with one of everything.

## Notes

Added in review (2026-12-21), not in the source: which pattern to follow when the project has more than
one.

Added in review (2026-12-27), not in the source: not copying a fault.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/plugins/devin/skills/ecc-conventions/SKILL.md#L120): "Follow existing patterns when adding new code"
- [palkan/layered-rails-skills](https://github.com/palkan/layered-rails-skills/blob/8fb4b26b674dc01612d582f0328bc6cf9bb0ce85/layered-rails/skills/layered-rails/workflows/plan.md#L242), in a Rails workflow: "follow conventions already in the codebase"
- [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice/blob/dbe0183e0a6aedd34db44ec1bcd9a458644e6b62/development-workflows/rpi/.claude/commands/rpi/implement.md#L586): "Follow existing patterns"
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/default.md#L18) (part): "existing code style and architecture patterns?"
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/existing-codebases/start-in-an-existing-codebase.md#L54) (part): "so Build stays consistent with the surrounding code"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-plan/references/agents/pattern-recognition-specialist.md#L5) (part): "existing patterns to follow"
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/openspec/specs/opsx-verify-skill/spec.md#L162) (part): "check if new code follows existing project patterns"

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: rules.design, first rule
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: opening paragraph, "Each rule names a place in the code that already follows it"
  origin: user
  backed_by: stated
```

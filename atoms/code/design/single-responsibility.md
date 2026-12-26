---
number: 87
id: code/single-responsibility
title: 'Single responsibility: propose a split when a file has two reasons to change'
kind: rule
summary: Propose a split when a file has two reasons to change, leaks its internals or is about to gain another responsibility; a small diff is no excuse.
scope: universal
applies_to: []
tags: [refactoring, modularity, design]
params: {}
requires: []
conflicts: []
related:
  - writing/smallest-diff-no-churn
  - code/dry
  - code/no-drip-conversions
enforced_by: []
status: draft
---

## Rule

- Propose an extraction when a file has two reasons to change, when its internals leak past a small
  contract, or when the task would pile another responsibility onto it. Do not wait until it breaks.
- Extract capabilities, not lines. A long file that only wires parts together is fine; the smell is the
  same values threaded through many of its parts. Do not build a mega-helper that re-exports everything
  the file had.
- "Keep the diff small" is not a reason to grow an orchestrator further.
- Raise a split as a normal improvement, not an exception, and say why when you advise leaving a file
  alone. This is guidance, not a gate: it does not authorize a split the user has not agreed to.

## Why

There are two ways to fail. One is an orchestrator that keeps growing because every change is kept
minimal. The other is a vanity shrink that moves the switchboard to another file without giving it a
clearer seam. Splitting by responsibility avoids both.

## Seen in practice

An earlier, stricter wording was read as a gate and produced cleanup work nobody had asked for, so the
rule was set back to advice.

## Notes

This qualifies `writing/smallest-diff-no-churn` for code a task is already changing: smallest correct
change, but not at the cost of piling another responsibility onto the file.

Added in review (2026-12-21), not in the source: "propose" in place of "extract", and that the rule does
not authorize a split the user has not agreed to.

Corrected in review (2026-12-25): the summary, which said to split a module you are already editing.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.github/prompts/refactor.prompt.md#L32)
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu/SKILL.md#L16)
- [palkan/layered-rails-skills](../../../research/488--palkan--layered-rails-skills--2026-12-23.md)
- [twostraws/SwiftUI-Agent-Skill](../../../research/6818--twostraws--SwiftUI-Agent-Skill--2026-12-23.md)
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md#L29) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/pragmatic-refactoring.mdc
  locator: first two paragraphs
  origin: unknown
  backed_by: incident
  date: 2026-06-23
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: pragmatic-refactoring entry
  origin: unknown
  backed_by: incident
```

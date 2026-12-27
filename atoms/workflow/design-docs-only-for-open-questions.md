---
number: 469
id: workflow/design-docs-only-for-open-questions
title: A design document only for a change that needs a design
kind: rule
summary: Write a proposal and design for a change with an open question, wide reach or a new mechanism; build a small settled change directly, with its usual records.
scope: universal
applies_to: []
tags: [specs, planning]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Use the full proposal, design and task list when a change has an open design question, spans several
packages or sessions, or adds a mechanism (a tool, a kind of test, a runtime part). Otherwise build
directly: one measured behavior, small code, no open question.

A direct change still gets its records: a row in the decision log; the merged spec edited in place, so
that it never says the opposite of the code; the reference documentation; and its tests.

Thinking and spikes need no plan; the plan starts once a direction is chosen. A tweak to how an existing
control behaves, with no new surface or data change, is built directly, and noted in an open plan for
that surface if there is one. Proposing is planning only; do not implement until asked to apply.

## Why

A proposal, a design and a task list cost the user reading time. For a small change, the decision-log
row and the spec edit carry the same facts.

## Seen in practice

The user objected to an agent proposing a new plan for every small interaction change.

## Further reading

- [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/): what a design
  document holds, and when not to write one.

## In other rule sets

- [bmad-code-org/BMAD-METHOD](../../research/57262--bmad-code-org--BMAD-METHOD--2026-12-23.md)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/comparison.md#L90) (part)
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/docs/engineering/ask-matt.md#L13) (part)
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md#L250) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/openspec.md
  locator: rule 11
  origin: user
  backed_by: stated
  date: 2026-11-02
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/use-openspec-for-significant-work.mdc
  locator: whole rule
  origin: user
  backed_by: incident
  date: 2026-11-02
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: use-openspec-for-significant-work entry
  origin: user
  backed_by: incident
  date: 2026-11-02
```

---
number: 465
id: workflow/ask-about-product-choices
title: Ask when a request leaves a product choice open
kind: rule
summary: When a request is silent on a choice where either guess means rework (editable or display-only), ask before building; do not re-ask once stated.
scope: universal
applies_to: []
tags: [product, questions, scope]
params: {}
requires: []
conflicts: []
related:
  - workflow/ask-before-removing-controls
  - workflow/design-docs-only-for-open-questions
enforced_by: []
status: draft
---

## Rule

- Some feature requests leave open a product decision where both answers are plausible and the wrong one
  means rework. Name those decisions for the project. When the user did not say, ask before
  implementing or fixing the design.
- When they choose the costlier answer, clarify its follow-on questions (which layouts, who may edit,
  which write path).
- Do not ask again when the request already answers it ("add a read-only X column").

## Why

Guessing either way creates rework. The two answers differ in cost: display-only ships fast, editable
needs pickers, permissions and a mutation path.

## Seen in practice

A new list column shipped display-only and then needed an editable follow-up.

## In other rule sets

- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-dispatcher/SKILL.md#L31): "Ask via the question tool if scope or target behavior is ambiguous"
- [github/spec-kit](../../research/156696--github--spec-kit--2026-12-23.md): "`clarify` asks before planning"
- [multica-ai/andrej-karpathy-skills](../../research/242874--multica-ai--andrej-karpathy-skills--2026-12-23.md): "Ask when there are several readings"
- [snarktank/ai-dev-tasks](../../research/7796--snarktank--ai-dev-tasks--2026-12-23.md): "Ask before writing the requirements"
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/aside.md#L126) (part): "Ask one clarifying question"
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/plugin-dev/agents/agent-creator.md#L168) (part):
  "Vague user request: Ask clarifying questions before generating"
- [bmad-code-org/BMAD-METHOD](../../research/57262--bmad-code-org--BMAD-METHOD--2026-12-23.md) (part): "Requirements before code"
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md#L101) (part): "turns a loose request into specific decisions"

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/list-column-editability.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-07-20
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: list-column-editability entry
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0063-surface-changes-are-product-decisions.md
  locator: Decision
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/project-conventions.mdc
  locator: '"When multiple equally valid implementation paths exist"'
  origin: unknown
  backed_by: stated
```

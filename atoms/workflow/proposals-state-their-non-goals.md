---
number: 485
id: workflow/proposals-state-their-non-goals
title: A proposal states its non-goals
kind: rule
summary: Every proposal has a section on what the change does not do, and a later review finding about something listed there is dropped.
scope: universal
applies_to: []
tags: [specs, planning, scope]
params: {}
requires: []
conflicts: []
related:
  - meta/planning-tool-config-carries-artifact-rules
  - workflow/no-unrequested-hardening
enforced_by: []
status: draft
---

## Rule

Every proposal for a change has a "Non-goals" section: what the change will not do, including what a
reader might expect of it. When the change is reviewed, drop a finding about something the section
lists.

## Why

A reviewer without the scope reports everything the change could have done. Stated non-goals settle
those points once, before the work, instead of again in each review.

## Further reading

- [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/): non-goals are
  things that could reasonably be goals but are left out on purpose.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/idea-refine/refinement-criteria.md#L112)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/prp-plan.md#L202)
- [Fission-AI/OpenSpec](../../research/77699--Fission-AI--OpenSpec--2026-12-23.md)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/spec/SKILL.md#L212)
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/extensions/assess/commands/speckit.assess.define.md#L33)
- [snarktank/ai-dev-tasks](https://github.com/snarktank/ai-dev-tasks/blob/efbffaac10e68c94e14aaa587c79b7d5015b5ebd/create-prd.md#L61)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-work/references/work-intake.md#L28) (part)
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/superpowers/specs/2026-05-05-platform-neutral-prose-design.md#L93) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: openspec/config.yaml
  locator: rules.proposal, first item
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, first bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-27
```

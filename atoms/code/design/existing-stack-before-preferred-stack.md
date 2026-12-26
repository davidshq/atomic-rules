---
number: 41
id: code/existing-stack-before-preferred-stack
title: Keep an existing project's stack; preferences are for new ones
kind: rule
summary: In an existing project use the libraries it already uses; the preferred stack applies only to a new project, and there you may suggest something better.
scope: personal
applies_to: []
tags: [dependencies, stack]
params:
  preferred_stack: the frameworks and libraries preferred for a new project
requires: []
conflicts: []
related:
  - code/follow-an-existing-pattern-and-name-it
  - sourcing/check-maintenance-before-adding-a-dependency
enforced_by: []
status: draft
---

## Rule

In an existing project, use the frameworks and libraries it already has. Do not bring in a preferred
one beside them. You may ask whether you can use a different stack, and must give your reasons.

In a new project, start from these: {{preferred_stack}}. If something else fits the project better,
recommend it and say why before you set it up.

## Why

A second library for a job the project already has covered means two ways to do everything. Without
a stated preference for new projects, the choice falls to whatever the agent saw most often.

## Variants

The source's list for TypeScript is React, Zustand, TanStack, Radix, Tailwind, Lucide and Zod.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/web-performance-auditor.md#L171)
- [emilkowalski/skills](../../../research/67698--emilkowalski--skills--2026-12-23.md)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/code-reviewer.md#L102) (part)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/templates/base/skill-content.md#L74) (part)

## Sources

```yaml
- repo: davidshq/dev-principles
  commit: 59987ac99317
  path: typescript/stack-choices.md
  locator: whole file
  origin: user
  backed_by: stated
```

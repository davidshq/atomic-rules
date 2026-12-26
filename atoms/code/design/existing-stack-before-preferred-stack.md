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

## Sources

```yaml
- repo: davidshq/dev-principles
  commit: 59987ac99317
  path: typescript/stack-choices.md
  locator: whole file
  origin: user
  backed_by: stated
```

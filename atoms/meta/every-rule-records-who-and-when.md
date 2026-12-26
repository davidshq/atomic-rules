---
number: 164
id: meta/every-rule-records-who-and-when
title: Every rule records who made it and when
kind: pattern
summary: Mark each rule with its author and date, and say so plainly when the agent wrote the rule itself.
scope: universal
applies_to: []
tags: [provenance]
params: {}
requires: []
conflicts: []
related:
  - sourcing/agent-text-is-not-a-user-ruling
  - meta/a-rule-carries-its-incident
enforced_by: []
status: draft
---

## Rule

When a rule is added, mark it with who decided it and the date, in parentheses after its title:
`(user, 2026-11-09)`. A rule the agent wrote without the user dictating it says so: `(written by the
agent on <date>, after the user asked whether a rule was needed)`. A later amendment to a rule gets its
own mark on the sentence it adds.

## Why

Rules pile up, and months later someone must decide whether one still applies. The mark shows whether
it is the user's ruling or the agent's own suggestion, and how old it is. Without it an agent treats
its own earlier text as the user's decision.

## In other rule sets

- [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/learn-taste/SKILL.md#L111) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: throughout, e.g. "(user, 2026-12-06)"
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"written by Claude on 2026-12-16, after the user asked whether a rule was needed"'
  origin: unknown
  backed_by: stated
```

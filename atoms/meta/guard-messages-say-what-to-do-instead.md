---
number: 166
id: meta/guard-messages-say-what-to-do-instead
title: A guard's message says what to do instead
kind: pattern
summary: A hook's refusal names the hook, the rule it enforces and the action to take instead; it asks the user only for what is the user's to allow.
scope: universal
applies_to: []
tags: [hooks, enforcement]
params: {}
requires: []
conflicts: []
related:
  - meta/enforce-a-rule-that-text-did-not-hold
  - safety/a-hook-refusal-is-not-an-error-to-work-around
enforced_by: []
status: draft
---

## Rule

Write each refusal of a hook as one message with three parts: which hook refused, which rule it
enforces, and what to do instead ("Move or rename it with `git mv`", "Scratch files go under
`<folder>`"). Choose between two answers on purpose:

- **Refuse** when there is a right way that the agent can take by itself. The reason goes to the agent.
- **Ask the user** when the action is allowed but is the user's to approve. The question goes to the
  user, for that one call.

## Why

A refusal that only says "blocked" sends the agent looking for another route to the same end. One that
names the alternative turns the refusal into the next step. Asking instead of refusing keeps a
legitimate action possible without handing the agent a way around the rule.

## Further reading

- [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents): an error should
  say what to do better, not only give a code.

## In other rule sets

- [mitsuhiko/agent-stuff](../../research/3270--mitsuhiko--agent-stuff--2026-12-23.md)
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/managed-agents-client-patterns.md#L110) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/hooks/guard_tool.py
  locator: the refusal strings in check_command, check_backslashes, check_path
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/hooks/README.md
  locator: 'first paragraph: refuse versus ask'
  origin: unknown
  backed_by: stated
  date: 2026-12-06
```

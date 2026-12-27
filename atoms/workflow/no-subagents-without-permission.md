---
number: 481
id: workflow/no-subagents-without-permission
title: No subagents unless the user allows it for that task
kind: rule
summary: Do the work inline and in order; spawn a subagent only when the user has allowed it for that task, and tell it not to spawn its own.
scope: personal
applies_to: []
tags: [subagents, delegation]
params: {}
requires: []
conflicts: []
related:
  - safety/a-yes-covers-one-action
enforced_by: []
status: draft
---

## Rule

No subagents unless the user explicitly allows it for that task. Do the work inline, sequentially.
Permission for one task does not carry over to the next. If a subagent is allowed, tell it not to
spawn subagents of its own.

A request for a result is not consent to delegate. Delegated work comes back without the context that
would have let the user correct it along the way.

## Why

Subagents multiply cost without the user choosing to pay it, their work comes back as a summary the user
cannot inspect, and each starts without the rules and context the main session has.

## Variants

A second source is milder: prefer a single agent, and spawn subagents only when it would make a big
difference, and even then ask first. It forbids them outright for code review, which is done in the
conversation.

## Notes

This is `personal`: many setups rely on subagents for parallel work.

Added in review (2026-12-22), not in the source: the Why; the source gives no reason.

## Further reading

- [A multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system): argues
  for subagents in broad research, and measures about 15 times the tokens of a chat.

## In other rule sets

- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/model-migration.md#L795) (part)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/fast.md#L93) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 1
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: General Configuration / Execution, last bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code reviews, first paragraph
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/ask-before-subagents.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-08-20
```

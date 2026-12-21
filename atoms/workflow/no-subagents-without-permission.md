---
id: workflow/no-subagents-without-permission
title: No subagents unless the user allows it for that task
kind: rule
summary: Do the work inline and in order; spawn a helper agent only when the user has allowed it for that task, and tell it not to spawn helpers of its own.
scope: personal
applies_to: []
tags:
- subagents
- delegation
requires: []
conflicts: []
related:
- safety/a-yes-covers-one-action
enforced_by: []
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 1
  origin: unknown
  backed_by: stated
---

## Rule

No subagents unless the user explicitly allows it for that task. Do the work inline, sequentially.
Permission for one task does not carry over to the next. If a subagent is allowed, tell it not to
spawn helpers of its own.

## Why

The source gives no reason. Likely ones: helpers multiply cost without the user choosing to pay it,
their work comes back as a summary the user cannot inspect, and each starts without the rules and
context the main session has.

## Notes

`personal`: many setups rely on subagents for parallel work.

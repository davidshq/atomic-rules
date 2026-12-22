---
id: workflow/no-subagents-without-permission
title: No subagents unless the user allows it for that task
kind: rule
summary: Do the work inline and in order; spawn a helper agent only when the user has allowed it for that task, and tell it not to spawn helpers of its own.
scope: personal
applies_to: []
tags: [subagents, delegation]
params: {}
requires: []
conflicts: []
related: [safety/a-yes-covers-one-action]
enforced_by: []
status: draft
sources:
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
---

## Rule

No subagents unless the user explicitly allows it for that task. Do the work inline, sequentially.
Permission for one task does not carry over to the next. If a subagent is allowed, tell it not to
spawn helpers of its own.

A request for a result is not consent to delegate. Delegated work comes back without the context that
would have let the user correct it along the way.

## Why

Helpers multiply cost without the user choosing to pay it, their work comes back as a summary the user
cannot inspect, and each starts without the rules and context the main session has.

## Notes

`personal`: many setups rely on subagents for parallel work.

Added in review (2026-12-22), not in the source: the Why; the source gives no reason.

## Variants

A second source is milder: prefer a single agent, and spawn subagents only when it would make a big
difference, and even then ask first. It forbids them outright for code review, which is done in the
conversation.

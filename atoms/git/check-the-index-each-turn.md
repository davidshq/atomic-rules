---
number: 141
id: git/check-the-index-each-turn
title: Check what is staged each time
kind: rule
summary: Before any review, commit message or statement about staged changes, run the status commands in that same turn and read the result.
scope: universal
applies_to: []
tags: [staging, review]
params: {}
requires: []
conflicts: []
related:
  - git/read-the-diff-before-describing-it
enforced_by: []
status: draft
---

## Rule

Before a review of the staged changes, a commit message, or any statement about what is staged, run
`git status --short` and `git diff --cached --stat` in that turn, and base what you say on that
output. Never rely on an earlier listing, a snapshot or your memory of it.

## Why

The user may commit, stage or unstage between turns. What was staged five minutes ago is not what is
staged now.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/code-reviewer.md#L23) (part)
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/AGENTS.md#L93) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/git.md
  locator: rule 13, first three bullets
  origin: user
  backed_by: stated
  date: 2026-11-09
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: General Configuration / Execution, "Commit messages must describe the staged patch"
  origin: unknown
  backed_by: stated
```

---
number: 490
id: workflow/start-each-session-from-the-status-file
title: Start each session from the status file
kind: rule
summary: Keep one status file with the current phase and next steps, and read it at the start of every session.
scope: universal
applies_to: []
tags: [session-start, status]
params:
  status_file: the path of the status file
requires: []
conflicts: []
related:
  - docs/keep-a-dated-decision-log
enforced_by: []
status: draft
---

## Rule

Start each session by reading `{{status_file}}`: the current phase, what comes next, the known bugs,
and what is waiting on the user. Keep its "next" and known-bugs parts current as work goes; the rest
is brought up to date at each merge into the main branch.

## Why

A session begins with no memory of the last one. One short file that always says where the project
stands replaces a guess made from recent commits.

## Further reading

- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents):
  a progress file lets a new session see quickly where the work stands.

## In other rule sets

- [addyosmani/agent-skills](../../research/126488--addyosmani--agent-skills--2026-12-23.md)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/save-session.md#L273)
- [gsd-build/get-shit-done](../../research/64007--gsd-build--get-shit-done--2026-12-23.md)
- [shanraisshan/claude-code-best-practice](../../research/75431--shanraisshan--claude-code-best-practice--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: '"Start each session by reading docs\todo\STATUS.md"'
  origin: unknown
  backed_by: stated
```

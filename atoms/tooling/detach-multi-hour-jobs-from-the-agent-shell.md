---
id: tooling/detach-multi-hour-jobs-from-the-agent-shell
title: Detach multi-hour jobs from the agent shell
kind: rule
summary: Start a job that runs for hours fully detached (nohup or setsid) with a log the user can tail; never as the agent shell's background child.
scope: universal
applies_to: []
tags: [shell, long-runs, background-processes]
params: {}
requires: []
conflicts: []
related:
  - tooling/tee-dont-hide-command-output
  - workflow/keep-working-while-a-run-goes
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/terminal-output-preference-details.mdc
    locator: table, last row
    origin: unknown
    backed_by: incident
    date: 2026-09-08
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: terminal-output-preference entry, material change
    origin: unknown
    backed_by: incident
    date: 2026-09-08
---

## Rule

- A job that runs for hours (mutation testing, a full data migration) is started detached from your shell:
  `nohup ... >> <log> 2>&1 </dev/null &`, or `setsid`, with the log in a place the user can `tail -f`.
- Do not start it as your shell's own background job.
- Afterwards, do not kill, wait on or re-parent that process unless the user asks.

## Why

A background job of the agent's shell is still the harness's child, and it is killed when the session
moves on.

## Seen in practice

Mutation runs were aborted that way at about five minutes and again at 14 percent, even after crash
recovery was wired in, and each restart looked to the user as if the agent had ended it.

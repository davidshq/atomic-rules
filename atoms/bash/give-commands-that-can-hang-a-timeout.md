---
id: bash/give-commands-that-can-hang-a-timeout
title: Give commands that can hang a timeout
kind: rule
summary: In a script nobody watches, run each command that can block on a lock, a device or a network under `timeout`, and treat exit code 124 as its own case.
scope: stack
applies_to: [bash]
tags: [robustness, cron]
params: {}
requires: []
conflicts: []
related:
  - code/every-network-call-has-a-timeout
  - code/scheduled-runs-hold-a-lock
  - code/a-check-that-could-not-run-is-not-a-failure
enforced_by: []
status: draft
---

## Rule

In a script that runs unattended, put `timeout <seconds>` before every command that can wait for
something outside the script: the network, a kernel lock, another program's lock, a mounted share.
Exit code 124 means that the time ran out. Log it as that, and take the fallback path. Do not read
it as a negative answer.

## Why

A command that hangs reports nothing. The script stands still, the next scheduled run stacks up
behind it, and nothing appears in the log.

## Seen in practice

A local command that lists kernel state blocked for more than 12 seconds while the system was busy,
and stopped a monitor that ran every minute.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/ISSUES_AND_TECH_DECISIONS.md
  locator: UDM Platform Constraints (What Doesn't Work or Isn't There)
  origin: unknown
  backed_by: incident
```

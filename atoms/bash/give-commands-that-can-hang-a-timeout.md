---
number: 6
id: bash/give-commands-that-can-hang-a-timeout
title: Give commands that can hang a timeout
kind: rule
summary: In a script nobody watches, run each command that may block on a lock, a device or a network under `timeout`, and treat exit codes 124 and 137 as a case apart.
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

In a script that runs unattended, put `timeout -k <grace> <seconds>` before every command that can wait
for something outside the script: the network, a kernel lock, another program's lock, a mounted share.
`-k` sends KILL to a command that ignores the first signal. Exit code 124 means that the time ran
out, and 137 that the command had to be killed. Log it as that, and take the fallback path. Do not
read it as a negative answer.

## Why

A command that hangs reports nothing. The script stands still, the next scheduled run stacks up
behind it, and nothing appears in the log.

## Seen in practice

A local command that lists kernel state blocked for more than 12 seconds while the system was busy,
and stopped a monitor that ran every minute.

## Notes

A process that is blocked inside the kernel cannot be ended even by KILL until that call returns.

Added in review (2026-12-23), not in the source: `-k` and exit code 137. Without `-k`, a command that
ignored the first signal ran to its own end.

## Further reading

- [timeout(1)](https://www.man7.org/linux/man-pages/man1/timeout.1.html): `--kill-after`, and what each exit status means.

## In other rule sets

- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-test.md#L239) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/ISSUES_AND_TECH_DECISIONS.md
  locator: UDM Platform Constraints (What Doesn't Work or Isn't There)
  origin: unknown
  backed_by: incident
```

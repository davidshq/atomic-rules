---
number: 15
id: bash/scheduled-scripts-do-not-rely-on-path
title: Scheduled scripts do not rely on the login PATH
kind: rule
summary: A script run by cron or systemd sets the PATH it needs and checks that each command exists before it starts work.
scope: stack
applies_to: [bash, cron, systemd]
tags: [scheduling, environment]
params: {}
requires: []
conflicts: []
related:
  - code/only-tools-the-target-machine-has
enforced_by: []
status: draft
---

## Rule

A script that cron or systemd starts sets its own `PATH`, with the system folders it needs such as
`/usr/sbin`. It checks at the start, with `command -v`, that every command it uses exists, and stops
with a message that names the missing one.

Test it once with the short environment that cron gives:
`env -i PATH=/usr/bin:/bin /bin/bash script.sh`. Name the `PATH`: without one, Bash fills in a longer
default of its own, and the test passes where cron fails.

## Why

Schedulers start a script with a short `PATH` and without the user's settings. A script that works
in a terminal then fails at night with "command not found", or takes the missing command for a
negative answer.

## Notes

The test with `env -i` was added in extraction.

Corrected in review (2026-12-23): the test did not set `PATH`, and Bash 5.3 then used a default that
included `/usr/sbin`.

## In other rule sets

- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/windows/polyglot-hooks.md#L154) (part), in a guide to agent hooks: "hook scripts should be self-contained and
  not depend on login-shell PATH setup"

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Platform-Specific Considerations
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Check Command Availability Before Use'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0027-enhanced-command-availability-checking.md
  locator: Decision
  origin: unknown
  backed_by: stated
```

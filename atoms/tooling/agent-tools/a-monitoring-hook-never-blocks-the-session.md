---
number: 355
id: tooling/a-monitoring-hook-never-blocks-the-session
title: A monitoring hook never blocks the session
kind: guard
summary: A session hook that only checks or reports always exits with success and changes nothing, so its own failure costs a warning, not the session.
scope: stack
applies_to: [claude-code]
tags: [hooks, monitoring]
params: {}
requires: []
conflicts: []
related:
  - meta/a-guard-has-tests-and-listed-limits
  - meta/guard-messages-say-what-to-do-instead
enforced_by: []
status: draft
---

## Check

A hook that watches something (whether a service is alive, whether data is fresh) prints its warning
and always exits with status 0, whatever it finds and even when it fails itself. It has a timeout of
a few seconds, because a hook that hangs holds the session up as well. It changes nothing, and it does
not do the work it is watching.

This is only for hooks that report. A hook that guards an action must refuse when the check fails.

## Why

A monitor is less important than what it monitors. If its own bug can stop a session, it becomes the
outage it was meant to report.

## Notes

Added in review (2026-12-23), not in the source: the timeout.

## Further reading

- [Hooks reference](https://code.claude.com/docs/en/hooks): what each exit code does in Claude Code, and
  the default limit of 600 seconds for a command hook.

## Sources

```yaml
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: CLAUDE.md
  locator: Watchdog; Key Design Decisions, "Fail-safe watchdog"
  origin: unknown
  backed_by: stated
```

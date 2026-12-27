---
number: 128
id: docs/log-each-session-as-it-happens
title: Log each session as it happens
kind: rule
summary: Keep one dated log file per working session with its decisions and milestones; create it at the start, update it as you go, and check it before a commit.
scope: personal
applies_to: []
tags: [session-log, decisions]
params:
  log_folder: where session logs are kept
requires: []
conflicts:
  - docs/dev-log-only-what-changes-a-later-decision
related:
  - docs/write-up-a-hard-problem-while-solving-it
  - docs/keep-a-dated-decision-log
enforced_by: []
status: draft
---

## Rule

Each working session has a log file, `{{log_folder}}/<date>_session-<number>_<topic>.md`. It holds
the decisions with their reasons, the milestones reached, and a short summary of each problem met.

- Create it at the start of the session and update it during the work, not at the end.
- Before a commit, check that it is up to date. If it is not, update it first.
- Use relative paths, and leave out private details of the machine.

## Why

A log written at the end is written from what is left in the context, and the reasons are the first
thing to be lost. The log lets a later session, or another person, see how the result came about.

## Notes

This is `personal`: the source publishes its logs so that others can learn from them. A project that
wants only what changes a later decision takes `docs/dev-log-only-what-changes-a-later-decision`
instead.

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: Logging System
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .cursor/rules/qb64fresh-logging.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
```

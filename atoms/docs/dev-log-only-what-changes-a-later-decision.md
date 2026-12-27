---
number: 119
id: docs/dev-log-only-what-changes-a-later-decision
title: A dev log holds only what would change a later decision
kind: rule
summary: The dev log is selective; write an entry only when someone months later would decide worse without it, such as a hazard or a costly mistake.
scope: universal
applies_to: []
tags: [documentation, maintainers, lessons]
params:
  dev_log: where maintainers record how things were found and measured
requires: []
conflicts:
  - docs/log-each-session-as-it-happens
related:
  - docs/changelog-entry-ships-with-the-change
  - database/migration-comments-state-the-decision
enforced_by: []
status: draft
---

## Rule

Keep the dev log, {{dev_log}}, selective. Write an entry only when a maintainer six months from now would
make a worse decision without it: a hazard others will hit, a pattern they must follow, a retrofit, or
rework that cost real time ("this took eleven follow-up migrations"). A routine feature gets changelog
entries and no dev log note at all.

Standing invariants live in a table at the top of the log and are updated when they really change;
dated notes below it are not rewritten.

## Why

A log with one entry per change is a second changelog nobody reads. A bar stated as a question lets an
agent decide, change by change, without either writing everything or writing nothing.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/changelog/README.md
  locator: the dev log bar
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/changelogs.mdc
  locator: last sentence
  origin: unknown
  backed_by: stated
  date: 2026-08-10
```

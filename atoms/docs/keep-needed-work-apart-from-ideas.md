---
number: 126
id: docs/keep-needed-work-apart-from-ideas
title: Keep needed work apart from ideas
kind: rule
summary: 'Use two lists: one for fixes and work that must be done, and one for things that would be nice; put a new item in the right one when you write it down.'
scope: universal
applies_to: []
tags: [todo, planning]
params:
  todo_file: the list of needed work
  ideas_file: the list of ideas for later
requires: []
conflicts: []
related:
  - docs/completed-work-moves-to-the-archive
  - docs/keep-a-monitor-for-worth-list
  - docs/keep-a-not-doing-list
enforced_by: []
status: draft
---

## Rule

Keep two lists. `{{todo_file}}` holds fixes and work that are needed. `{{ideas_file}}` holds
improvements that would be nice but that nothing depends on. When a review or a task turns up
something that is outside the present change, write it in the right list instead of doing it.

## Why

In one mixed list the ideas soon outnumber the work, and the few items that matter are lost among
them. A place for ideas also makes it easier to leave them out of the present change.

## Variants

Both sources call the files `TODO.md` and `FUTURE.md`.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/code-review.md
  locator: '"Are there any TODOs"'
  origin: user
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/project-conventions.mdc
  locator: '"add suggestions to FUTURE.md"'
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/commands/review-code.md
  locator: '"Are there any TODOs"'
  origin: user
  backed_by: stated
```

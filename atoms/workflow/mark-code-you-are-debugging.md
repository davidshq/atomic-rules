---
number: 480
id: workflow/mark-code-you-are-debugging
title: Mark code you are debugging
kind: rule
summary: While debugging a function that other sessions could also edit, put a comment with your session name above it, and remove it when you are done.
scope: universal
applies_to: []
tags: [concurrent-edits, debugging, sessions]
params: {}
requires: []
conflicts: []
related:
  - workflow/files-may-change-while-you-work
  - code/remove-debug-code-do-not-comment-it-out
enforced_by: []
status: draft
---

## Rule

When several sessions work in one checkout, put a comment above a function while you are debugging
it, for example `# AGENT <session name> DEBUGGING`. When you find another session's marker, leave
that function alone and say so. Remove your marker when you are done.

## Why

Two sessions that debug the same function undo each other's experiments, and each draws wrong
conclusions from the other's edits. A marker in the code is where the second session will look.

## Notes

Useful only when sessions share a checkout. Sessions with a worktree each do not need it.

Added in extraction, not in the source: what to do on finding another session's marker, which the
source implies.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/debugging.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: CLAUDE.md
  locator: Important Guidelines, item 7
  origin: unknown
  backed_by: stated
```

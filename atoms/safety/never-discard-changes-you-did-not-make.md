---
number: 235
id: safety/never-discard-changes-you-did-not-make
title: Never discard working-tree changes you did not make
kind: rule
summary: Do not checkout, restore, reset or overwrite changes you did not make this turn; they are usually another session's work. Revert only on request.
scope: universal
applies_to: []
tags: [git, concurrency]
params: {}
requires: []
conflicts: []
related:
  - git/user-owns-the-index
  - safety/check-other-sessions-before-resetting-shared-state
enforced_by: []
status: draft
---

## Rule

- Leave alone any working-tree change you did not make in this turn. Do not discard it with
  `git checkout --`, `git restore`, `git reset`, `git stash`, or by writing over the file.
- Unrelated diffs are usually another session's work in progress. Mention them when they affect a
  commit or pull request the user asked for, and ask before touching a file someone else is editing.
- Revert a path only when the user explicitly asks you to.

## Why

Another session's work in progress exists only in the working tree, so discarding it destroys it for
good.

## Seen in practice

During a "cleanup", an agent ran `git checkout --` on a file it had never touched and destroyed another
session's edits. The rule names each verb because "do not revert" was not read as covering `restore`
or a plain overwrite.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/no-revert-unrelated-work.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-07-17
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: no-revert-unrelated-work entry
  origin: unknown
  backed_by: incident
```

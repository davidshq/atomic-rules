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
  - safety/check-before-resetting-shared-state
  - workflow/files-may-change-while-you-work
enforced_by: []
status: draft
---

## Rule

- Leave alone any working-tree change you did not make in this turn. Do not discard it with
  `git checkout --`, `git restore`, `git reset`, `git stash`, `git clean` (which deletes new files), or by
  writing over the file.
- Unrelated diffs are usually another session's work in progress. Mention them when they affect a
  commit or pull request the user asked for.
- Before you edit a file that holds such changes, read it again, and keep them. If your edit would conflict
  with them, stop and ask.
- Revert a path only when the user explicitly asks you to.

## Why

Another session's work in progress exists only in the working tree, so discarding it destroys it for
good.

## Seen in practice

During a "cleanup", an agent ran `git checkout --` on a file it had never touched and destroyed another
session's edits. The rule names each verb because "do not revert" was not read as covering `restore`
or a plain overwrite.

## Notes

Corrected in review (2026-12-26): the source asks before touching any file someone else is editing. That
contradicted `workflow/files-may-change-while-you-work`, so the agent now asks only on a conflict.

Added in review (2026-12-27), not in the source: `git clean`.

## In other rule sets

- [earendil-works/pi](../../research/128952--earendil-works--pi--2026-12-23.md): "Several sessions share one folder: no stash, no reset"
- [steipete/agent-scripts](../../research/7740--steipete--agent-scripts--2026-12-23.md): "Unknown changes belong to another agent"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/skills.md#L1550) (part): "only when the tree really has uncommitted work they would discard"
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-executor.md#L543) (part): "blanket working-tree resets that discard files"
- [obra/superpowers](../../research/342894--obra--superpowers--2026-12-23.md) (part): "Never delete files that were never committed"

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

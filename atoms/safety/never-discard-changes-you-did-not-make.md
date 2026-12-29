---
number: 235
id: safety/never-discard-changes-you-did-not-make
title: Never discard working-tree changes you did not make
kind: rule
summary: Do not checkout, restore, reset or overwrite changes you did not make this turn; they are usually another session's work. Revert only on request.
scope: universal
applies_to: []
tags: [git, concurrency, concurrent-edits, sessions]
params: {}
requires: []
conflicts: []
related:
  - git/user-owns-the-index
  - safety/check-before-resetting-shared-state
  - workflow/mark-code-you-are-debugging
enforced_by: []
status: draft
---

## Rule

- The user, or another session, may edit files while you work. That is normal, so do not stop for it.
- Leave alone any working-tree change you did not make in this turn. Do not discard it with
  `git checkout --`, `git restore`, `git reset`, `git stash`, `git clean` (which deletes new files), or by
  writing over the file.
- Unrelated diffs are usually another session's work in progress. Mention them only when they matter: they
  affect a commit or pull request the user asked for, an edit of yours no longer applies, or a script of
  yours could overwrite them.
- Before you edit a file that may hold such changes, read it again, and keep them. If your edit would conflict
  with them, stop and ask.
- Revert a path only when the user explicitly asks you to.

## Why

Another session's work in progress exists only in the working tree, so discarding it destroys it for
good. An agent that does not look before it writes loses that work too, and one that treats every outside
edit as an incident interrupts the user about the user's own work.

## Seen in practice

During a "cleanup", an agent ran `git checkout --` on a file it had never touched and destroyed another
session's edits. The rule names each verb because "do not revert" was not read as covering `restore`
or a plain overwrite.

## Notes

Corrected in review (2026-12-26): the source asks before touching any file someone else is editing. That
contradicted `workflow/files-may-change-while-you-work`, so the agent now asks only on a conflict.

Added in review (2026-12-27), not in the source: `git clean`.

Merged in review (2026-12-27): `workflow/files-may-change-while-you-work` was folded into this atom.

## In other rule sets

- [earendil-works/pi](../../research/128952--earendil-works--pi--2026-12-23.md): "Several sessions share one folder: no stash, no reset"
- [steipete/agent-scripts](../../research/7740--steipete--agent-scripts--2026-12-23.md): "Unknown changes belong to another agent"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-doc-review/references/open-questions-defer.md#L75) (part): "Before every append, re-read the document from disk"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/skills.md#L1550) (part): "only when the tree really has uncommitted work they would discard"
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-executor.md#L543) (part): "blanket working-tree resets that discard files"
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/writing-fragments/SKILL.md#L75) (part): "Before every write: re-read the file from disk."
- [obra/superpowers](../../research/342894--obra--superpowers--2026-12-23.md) (part): "Never delete files that were never committed"
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/api-version-migration.md#L26) (opposite): an unexpected change means another process is at work: stop and
  investigate.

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
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Scope, last bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-23
```

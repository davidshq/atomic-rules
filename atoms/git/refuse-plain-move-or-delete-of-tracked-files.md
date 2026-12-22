---
id: git/refuse-plain-move-or-delete-of-tracked-files
title: Refuse a plain move or delete of a tracked file
kind: guard
summary: A pre-tool hook that refuses `mv`, `rm` and their PowerShell forms when the first path is tracked by git.
scope: stack
applies_to: [claude-code]
tags: [hooks, renames]
params: {}
requires: []
conflicts: []
related:
  - git/rename-tracked-files-with-git-mv
enforced_by: []
status: draft
---

## Check

A `PreToolUse` hook on `Bash|PowerShell` finds each `mv`, `rm`, `Move-Item`, `Remove-Item`, `del` or
`rmdir` in the command and takes its first path argument. It runs
`git ls-files --error-unmatch -- <path>`. If git tracks the path, the hook exits 2 with: "`<path>` is
tracked by git. Move or rename it with `git mv`; a deletion is the user's call: say which file and
why." Untracked files pass.

## Why

A plain move loses the file's history, and a plain delete takes a decision that belongs to the user. A
refusal at the tool call holds where a written rule is forgotten.

## Seen in practice

The agent deleted and re-created files where a rename was asked for, against the written rule.

## Notes

Only the first path of each command is checked, and a move done inside a script is not seen.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/hooks/guard_tool.py
  locator: MOVE_OR_DELETE, tracked, check_command
  origin: unknown
  backed_by: incident
```

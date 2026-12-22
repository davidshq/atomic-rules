---
id: git/rename-tracked-files-with-git-mv
title: Move tracked files with git mv
kind: rule
summary: Move or rename a tracked file with `git mv`, never a plain `mv`, so that its history follows it.
scope: universal
applies_to: []
tags: [renames, history]
params: {}
requires: []
conflicts: []
related:
  - git/user-owns-the-index
enforced_by:
  - git/refuse-plain-move-or-delete-of-tracked-files
status: draft
---

## Rule

Move or rename a file that git tracks with `git mv`, never with a plain `mv` or by writing a new file
and deleting the old one. Deleting a tracked file is the user's call: say which file and why.

## Why

`git mv` records the change as a rename, so `git log --follow` and blame keep working. A plain move
shows as a deletion and an unrelated new file, and a reviewer cannot see what changed inside it.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: Explicit Human Rules, rule 1, "One exception"
  origin: user
  backed_by: stated
```

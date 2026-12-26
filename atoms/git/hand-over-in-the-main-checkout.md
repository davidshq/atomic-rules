---
number: 145
id: git/hand-over-in-the-main-checkout
title: Hand work over in the repo's own checkout, one piece at a time
kind: rule
summary: Work done in a worktree is brought into the main folder, unstaged and on the branch in progress, one piece after the last is committed.
scope: personal
applies_to: []
tags: [worktrees, handover]
params: {}
requires: []
conflicts: []
related:
  - git/user-owns-the-index
enforced_by: []
status: draft
---

## Rule

The user stages and commits in the repo's main folder, never in a worktree. When you worked in a
worktree:

- Bring the work into the main folder only after the work before it is committed.
- Make the patch with `git add -N .` and then `git diff HEAD --binary` in the worktree. Without the first,
  new files are left out; without `HEAD`, so is what is already staged, such as a `git mv`. This
  `git add -N` is allowed because the worktree has an index of its own. Apply it with a
  plain `git apply` (never `-3` or `--index`, which stage).
  Compare the list of files in both places, then remove the worktree. Say it is ready, and bring the
  next piece only after this one is committed.
- Put it on the branch the main folder is on. A worktree's own branch is scaffolding, deleted when the
  work is over. A branch of its own is only for when the user asks.
- Before switching the main folder to another branch, check that nothing running is about to read it.

## Why

The user reviews and commits in one place. Work that waits in several worktrees or on several branches
cannot be staged piece by piece, and has to be collected first.

## Seen in practice

Three fixes waited in three worktrees where the user could not commit them one by one. Later, three
pieces of work were each handed over on a branch of their own, when they belonged on the branch in
progress.

## Notes

Added in review (2026-12-23), not in the source: how to make the patch so that it holds new and renamed
files, and comparing the files before the worktree is removed. In a test, `git diff` without `HEAD` left
out a file renamed with `git mv`, and the patch still applied without an error.

## Further reading

- [git worktree](https://git-scm.com/docs/git-worktree): `remove` refuses a worktree with untracked or
  modified files unless it is forced.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/git.md
  locator: rule 18
  origin: user
  backed_by: incident
  date: 2026-11-18
```

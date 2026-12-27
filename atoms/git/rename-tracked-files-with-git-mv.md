---
number: 155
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

When the content must change a lot as well, leave that for a later commit.

## Why

Git does not record renames: it recognizes one when a deleted and a new file in the same commit are
alike. `git mv` stages both halves together. After a plain move they show as a deletion and an untracked
file, and staging only one of them loses the link, and `git log --follow` with it.

## Notes

Corrected in review (2026-12-23): the Why said that `git mv` records a rename. Added in review, not in
the source: leaving a large change of content for a later commit.

## Further reading

- [Pro Git, moving files](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository): Git stores no metadata about a rename, and `git mv` is the same as
  moving the file, removing the old path and adding the new one.

## In other rule sets

- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/start/upgrade-from-v6.md#L89)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-compound/references/refresh/per-action-flows.md#L40)
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/misc/scaffold-exercises/SKILL.md#L69)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: Explicit Human Rules, rule 1, "One exception"
  origin: user
  backed_by: stated
```

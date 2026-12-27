---
number: 157
id: git/user-owns-the-index
title: The user owns the index
kind: rule
summary: The agent never stages, unstages or stashes; it leaves changes in the working tree and says which files to stage.
scope: personal
applies_to: []
tags: [staging, commits]
params: {}
requires: []
conflicts: []
related:
  - safety/a-yes-covers-one-action
  - git/rename-tracked-files-with-git-mv
  - testing/compare-versions-side-by-side-not-in-place
enforced_by:
  - git/ask-before-index-commands
status: draft
---

## Rule

Never stage or unstage files, and never stash or unstash. That covers `git add`, `git rm --cached`,
`git reset`, `git restore --staged`, `git stash`, and `git commit -a` or `git commit <paths>`, which
stage implicitly. The one exception: move or rename a tracked file with `git mv`, which stages only that
move. Never change what the user has staged. Leave your changes in the working tree and say which files
to stage.

Files may show up staged without your doing anything, because the editor or the user staged them. Leave
them alone. To remove a file you created, delete it with a plain `rm`; deleting a tracked file is the
user's call. To test old code, copy files to a scratch folder and back instead of stashing.

`git cherry-pick` and `git merge` change the index too: run one only after asking for and getting
approval for that specific pick or merge. Once a merge is approved, resolving its conflicts may stage
the merge's own paths. Do not work around a refused merge with plumbing.

You may ask to run one of these commands: say which command and why, and run it only if the user
allows it. A yes covers that one command, not the next.

## Why

The index is where the user reviews work and decides what goes into a commit. An agent that stages
mixes its changes with what the user had already chosen, and the user can no longer tell what they
approved.

## Seen in practice

To avoid asking, an agent built a merge with `git merge-tree` and a hand-written `MERGE_HEAD`. That
left the main branch's new files untracked, so a later `git commit -a` would have silently dropped
them from the merge.

## Notes

This is `personal` because many people want the agent to commit. It conflicts with any rule that has
the agent commit its own work.

A plan or task list generated for the user leaves out staging, committing and merging; a second
source's planning config says so in its rules for task lists.

Restored in review (2026-12-21) from the source: the `git mv` exception, which extraction had moved to
`git/rename-tracked-files-with-git-mv`. Added in review, not in the source: that deleting a tracked
file is the user's call.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/orch-review.md#L32) (part)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/references/finalize.md#L37) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: Explicit Human Rules, rule 1
  origin: user
  backed_by: stated
  date: 2026-12-06
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: General Configuration / Execution, "Do not stage or unstage changes; ask before cherry-picking or merging"
  origin: unknown
  backed_by: incident
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: rules.tasks, last rule
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Scope, "Never commit, push, stage, branch, stash or open PRs"
  origin: unknown
  backed_by: stated
  date: 2026-09-23
- repo: davidshq/garden
  commit: 1aa574318178
  path: content/AGENTS.md
  locator: last bullet
  origin: unknown
  backed_by: stated
```

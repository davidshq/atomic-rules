---
id: git/user-owns-the-index
title: The user owns the index
kind: rule
summary: The agent never stages, unstages or stashes; it leaves changes in the working tree and says which files to stage.
scope: personal
applies_to: []
tags:
- staging
- commits
requires: []
conflicts: []
related:
- safety/a-yes-covers-one-action
- git/rename-tracked-files-with-git-mv
enforced_by:
- git/ask-before-index-commands
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: Explicit Human Rules, rule 1
  origin: user
  backed_by: stated
  date: '2026-12-06'
---

## Rule

Never stage or unstage files, and never stash or unstash. That covers `git add`, `git rm --cached`,
`git reset`, `git restore --staged`, `git stash`, and `git commit -a` or `git commit <paths>`, which
stage implicitly. Never change what the user has staged. Leave your changes in the working tree and
say which files to stage.

You may ask to run one of these commands: say which command and why, and run it only if the user
allows it. A yes covers that one command, not the next.

## Why

The index is where the user reviews work and decides what goes into a commit. An agent that stages
mixes its changes with what the user had already chosen, and the user can no longer tell what they
approved.

## Notes

This is `personal` because many people want the agent to commit. It conflicts with any rule that has
the agent commit its own work.

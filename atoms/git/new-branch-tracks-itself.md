---
id: git/new-branch-tracks-itself
title: A new branch tracks itself, never the main branch
kind: rule
summary: Create a branch so that its upstream is a branch of the same name, not the main branch.
scope: universal
applies_to: []
tags: [branches]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/git.md
    locator: rule 12
    origin: unknown
    backed_by: stated
    date: 2026-11-07
---

## Rule

When you create a branch, do not let it track the main branch. Create it without tracking
(`git switch -c <name>`, or `--no-track` when branching from a remote branch), and set its upstream to
a remote branch of its own name on the first push (`git push -u origin <name>`).

## Why

The source gives no reason. The likely one: a branch that tracks the main branch pushes to it with a
bare `git push` under some configurations, and `git status` then compares the branch with the wrong
thing.

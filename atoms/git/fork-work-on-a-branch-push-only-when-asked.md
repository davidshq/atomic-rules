---
id: git/fork-work-on-a-branch-push-only-when-asked
title: Work on a fork goes on a branch, and is pushed only when asked
kind: rule
summary: Changes to a fork of someone else's project go on a branch, never its main branch, in that project's style; push and open pull requests only when the user asks.
scope: universal
applies_to: []
tags: [forks, upstream, pull-requests]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: AGENTS.md
    locator: working rule 2, the fork bullet
    origin: unknown
    backed_by: stated
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/other-projects.md
    locator: rule 3, the fork tier
    origin: unknown
    backed_by: stated
---

## Rule

When changing a fork of another project that will be offered back: work on a branch of the fork, never
on its main branch; write in that project's own style, not this one's; give each pull request a branch
of its own. Push, and open a pull request, only when the user asks.

## Why

The fork's main branch must stay able to follow the original. A pull request speaks for the user to
other maintainers, so the user decides when it is sent.

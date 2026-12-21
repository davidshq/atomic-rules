---
id: workflow/review-upstream-commits-at-each-release
title: Review the upstream project's new commits at each release
kind: rule
summary: At each merge into the main branch, read every upstream commit since the last review and give each one a recorded result.
scope: universal
applies_to: []
tags: [upstream, release]
params:
  upstream: the project being followed, and where its clone is
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/documents.md
    locator: rule 7, last bullet
    origin: user
    backed_by: stated
    date: 2026-11-12
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: .claude/skills/release/SKILL.md
    locator: section 2
    origin: user
    backed_by: stated
    date: 2026-11-12
---

## Rule

At each merge into the main branch, review the new commits of {{upstream}}:

1. Update the clone by a fast-forward pull, and change nothing else in it.
2. Read every commit since the one the status file names as last reviewed, merges included. For a
   commit that touches behavior, read its diff or its tests, not only its title.
3. Give each commit one result: already the same here, wanted (a backlog row that names the commit),
   or not relevant.
4. Record the review, and update the last-reviewed commit in the status file.

## Why

A project that reimplements, ports or forks another drifts from it without anyone deciding so. A
review tied to each release keeps the list of differences a set of choices.

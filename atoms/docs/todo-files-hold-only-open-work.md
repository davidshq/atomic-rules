---
id: docs/todo-files-hold-only-open-work
title: To-do files hold what is still to do
kind: rule
summary: A done to-do item is removed, not ticked or archived; what is worth keeping about it goes into the permanent document it belongs to.
scope: universal
applies_to: []
tags: [todo, documentation]
params: {}
requires: []
conflicts: []
related:
  - docs/completed-work-moves-to-the-archive
  - docs/keep-a-not-doing-list
  - docs/append-only-histories-are-never-rewritten
enforced_by: []
status: draft
---

## Rule

To-do files hold what is still to do, not what is done. A finished item is removed; its record is the
commit. When part of an item is built, that part leaves the item. What is worth keeping (how it works
now, a rule later work follows) goes into the permanent document it belongs to, and the item points
there.

## Why

A to-do list that keeps its done items stops being a list of work. The reader has to find the open
ones among them each time.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/documents.md
  locator: rule 7, "The files in docs\todo\ hold what is still to do, not what is done"
  origin: user
  backed_by: stated
  date: 2026-12-18
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Documentation, second bullet, "Remove an entry when it is done"
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Writing in the repo, "todo.md holds open items only"
  origin: unknown
  backed_by: stated
  date: 2026-09-23
```

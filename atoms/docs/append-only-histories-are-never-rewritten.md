---
id: docs/append-only-histories-are-never-rewritten
title: Append-only histories are never rewritten
kind: rule
summary: Name the files that are append-only histories; never delete, truncate or rewrite them, and a cleanup or a stale date is not permission to.
scope: universal
applies_to: []
tags: [documentation, history, cleanup]
params: {}
requires: []
conflicts: []
related:
  - docs/todo-files-hold-only-open-work
  - docs/describe-the-present-not-the-history
  - testing/record-only-the-coverage-actually-run
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/living-histories.mdc
    locator: whole rule
    origin: unknown
    backed_by: incident
    date: 2026-08-13
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: living-histories entry
    origin: unknown
    backed_by: incident
---

## Rule

- List, in the rule, the files that are living histories (an audit of what each commit changed, a
  brainstorm log, a log of full test runs). Do not delete, truncate, reword or prune them.
- A documentation scrub, a to-do cleanup or an old date is not consent. Mark a done item in place
  instead of removing it, and add new entries the way the file's own instructions say.
- Append to the test-run log after a full run you worked through, not for a single spec or a hook run.

## Why

Agents deleted the commit audit during a cleanup of the to-do folder, and later scrubs removed ticked
rows from the brainstorm log. Both read as clutter to an agent tidying up, and both were records nothing
else held.

## Notes

This marks an exception to the practice of removing done to-do items (`docs/todo-files-hold-only-open-work`):
a file declared a history keeps its ticked rows.

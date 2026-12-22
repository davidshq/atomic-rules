---
id: docs/changelog-entry-ships-with-the-change
title: The changelog entry ships with the change
kind: rule
summary: Add the changelog entry in the step that finishes the change, when it is archived or committed; never claim unfinished work shipped.
scope: universal
applies_to: []
tags: [changelog, documentation, release]
params: {}
requires: []
conflicts: []
related:
  - docs/dev-log-only-what-changes-a-later-decision
  - docs/code-change-updates-its-docs-in-the-same-change
  - docs/one-home-per-kind-of-information
  - docs/one-changelog-per-audience
  - meta/place-each-convention-by-when-it-must-fire
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/changelogs.mdc
    locator: whole rule
    origin: unknown
    backed_by: stated
    date: 2026-08-10
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/changelog/README.md
    locator: file table and where-does-a-change-go table
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: openspec/config.yaml
    locator: operations.archive.guidance, second item
    origin: unknown
    backed_by: stated
---

## Rule

- Add the changelog entries in the same step that finishes the change: when its plan is archived, or in
  the same commit when there is no plan.
- Do not say that unfinished work shipped. Use an "Unreleased" heading or wait.
- Skip pure refactors, tests, tooling and spec-only changes.
- Entries are dated and append-only; earlier ones are not rewritten.

## Why

A changelog written later from memory misses things.

## Notes

Load this rule always, not only for changelog paths: its trigger is an action, not a file. In the source,
scoped to paths, a code-only commit never loaded it.

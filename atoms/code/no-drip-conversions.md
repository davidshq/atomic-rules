---
id: code/no-drip-conversions
title: No drip conversions
kind: rule
summary: Do not migrate an old pattern file by file as files are touched; convert it in one named change, or leave it. Refactor-only changes need a request.
scope: universal
applies_to: []
tags: [refactoring, migration, scope]
params: {}
requires: []
conflicts: [rails/partials-declare-their-locals]
related:
  - workflow/ask-before-structural-churn
  - code/extract-when-responsibilities-pile-up
  - tooling/lint-ratchet-with-a-per-file-baseline
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/pragmatic-refactoring.mdc
    locator: drip conversions and refactor-only PR sentences
    origin: unknown
    backed_by: stated
    date: 2026-06-23
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: pragmatic-refactoring entry
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/adr/0053-refactors-ship-as-their-own-changes.md
    locator: Decision
    origin: unknown
    backed_by: stated
---

## Rule

- Do not adopt "convert the old pattern as files are touched" as a way to migrate. Either plan the
  conversion as one named change and do it, or leave the old pattern alone.
- Do not open refactor-only changes unless the user asked for cleanup. Refactors that are wanted ship as
  their own changes, not mixed into feature work.

Small, local extractions still ride along with the feature that needs them. A large one ships as its
own change that states "no user-facing behavior changes" as a claim the existing tests can check.

## Why

An "as you go" cleanup competes with all the other rules that keep producing the old pattern, and the old
pattern wins: the codebase ends up with both, indefinitely, and every reader must know both.

## Notes

This is the opposite answer to `rails/partials-declare-their-locals`, which converts each partial when it
is touched for another reason. A lint baseline (`tooling/lint-ratchet-with-a-per-file-baseline`) is a
middle way: it stops new uses without forcing a sweep.

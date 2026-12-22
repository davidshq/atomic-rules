---
id: docs/generated-numbers-never-by-hand
title: Generated numbers are never written by hand
kind: rule
summary: Counts and other figures that a tool computes are written by that tool, at the moment it runs, never edited by hand or narrated in prose.
scope: universal
applies_to: []
tags: [documentation, generated, counts]
params: {}
requires: []
conflicts: []
related: [docs/describe-the-present-not-the-history]
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: openspec/config.yaml
    locator: rules.tasks, second entry
    origin: unknown
    backed_by: stated
    date: 2026-10-16
---

## Rule

A count or figure that a tool can compute (tests per suite, pass rates, coverage) is written into the
documents by that tool, between markers it owns, when it runs. Never edit those numbers by hand, and
do not add a "progress" paragraph that restates them.

## Why

A hand-written count is wrong the next time anything changes. One the tool writes is wrong only if the
tool has not run, and a check can tell when that is.

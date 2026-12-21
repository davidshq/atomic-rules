---
id: meta/plans-name-standing-rules-once
title: A plan names the standing rules once, and states only what differs
kind: rule
summary: 'A plan or task list does not restate the project''s standing rules; it says "Standing rules: <file>" in one line and names only what this change does differently.'
scope: universal
applies_to: []
tags: [planning, tasks, context]
params:
  rules_file: the root rules file
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: openspec/config.yaml
    locator: rules.tasks, first entry
    origin: unknown
    backed_by: stated
    date: 2026-10-16
---

## Rule

Do not restate the project's standing rules in a plan's header or in its tasks: not the testing
cadence, not the git rules, not the editing rules. Write at most one line: "Standing rules:
`{{rules_file}}`." Name only what this change does differently from them.

## Why

Restated rules go stale the moment the rules file changes, and the plan then contradicts it. They also
bury the few things specific to this change among lines every plan repeats.

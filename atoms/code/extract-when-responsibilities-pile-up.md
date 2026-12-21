---
id: code/extract-when-responsibilities-pile-up
title: Extract when a file's responsibilities pile up
kind: rule
summary: Split a module when it has two reasons to change, leaks internals or you are already editing it; a small diff is no reason to grow an orchestrator.
scope: universal
applies_to: []
tags: [refactoring, modularity, design]
params: {}
requires: []
conflicts: []
related: [writing/smallest-diff-no-churn, code/extract-on-the-second-copy, code/no-drip-conversions]
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/pragmatic-refactoring.mdc
    locator: first two paragraphs
    origin: unknown
    backed_by: stated
    date: '2026-06-23'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: pragmatic-refactoring entry
    origin: unknown
    backed_by: stated
---

## Rule

- Extract when a file has two reasons to change, when its internals leak past a small contract, or when
  you are already editing it for the task, not only after it breaks.
- Extract capabilities, not lines. A long file that only composes hooks and sections is fine; the smell is
  props fanning out through it. Do not build a mega-helper that re-exports the whole page.
- "Keep the diff small" is not a reason to grow an orchestrator further.
- Advise a split as a normal improvement, and say why when you advise leaving a file alone. This is
  guidance, not a gate.

## Why

The source names two failure modes: a growing orchestrator left untouched behind "minimal diff", and
vanity shrinks that move a switchboard elsewhere without a clearer seam. The advisory tone was restored
after the rule, read as a gate, produced unrequested cleanup work.

## Notes

This qualifies `writing/smallest-diff-no-churn` for code a task is already changing: smallest correct
change, but not at the cost of piling another responsibility onto the file.

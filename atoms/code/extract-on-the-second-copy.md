---
id: code/extract-on-the-second-copy
title: Extract shared logic on the second copy
kind: rule
summary: When two places repeat the same logic, extract it now; stop where sharing would need mode flags or optional props, and share only the identical core.
scope: universal
applies_to: []
tags: [dry, refactoring, design]
params: {}
requires: []
conflicts: []
related: [code/reuse-the-helper-that-exists, code/extract-when-responsibilities-pile-up, code/no-drip-conversions]
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/pragmatic-refactoring.mdc
    locator: DRY default sentences
    origin: user
    backed_by: incident
    date: '2026-12-06'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: pragmatic-refactoring DRY default entry
    origin: user
    backed_by: incident
    date: '2026-12-06'
---

## Rule

- When two or more places repeat the same logic, extract it. Do not wait for a third copy, or for the
  copies to drift.
- Stop where sharing would need mode flags or a bag of optional props to cover real differences between
  callers. Share the identical core and keep the differences in each caller.
- A helper with only one caller is not this rule; that is premature abstraction.

## Why

Copies drift: a review found an Escape-key fix in one tooltip component that its near-twin never got,
and no commit had ever touched both. The maintainer settled the default as favoring shared code unless
sharing itself becomes the problem. "Wait for the rule of three" and "duplication is cheaper than the
wrong abstraction" were being used to leave known copies in place when a clean seam existed.

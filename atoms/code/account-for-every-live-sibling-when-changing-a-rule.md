---
id: code/account-for-every-live-sibling-when-changing-a-rule
title: Account for every live sibling when changing a rule
kind: procedure
summary: When changing who may do something, list every live implementation from the running system's catalog, then mark each updated or deliberately left.
scope: universal
applies_to: []
tags: [permissions, refactoring, database]
params: {}
requires: []
conflicts: []
related: [database/set-function-options-in-the-definition, testing/guard-non-behavioral-code-structurally]
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/sql-expert-review.mdc
    locator: Predicate drift paragraph
    origin: unknown
    backed_by: incident
    date: '2026-06-24'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: sql-expert-review entry, predicate drift trigger
    origin: unknown
    backed_by: incident
---

## Steps

1. When a change alters a permission or visibility rule that several functions, endpoints or policies
   apply, list every **live** implementation that touches the same data. Query the running system's
   catalog where there is one (for a database, the stored function bodies), not the history of
   migration files, which returns every past copy and no sign of which is current.
2. For each one, record in the change: updated to the new rule, or a deliberate true negative and why.
3. Add a test scenario for each surface the rule now covers.

## Why

In the source, a sharing change updated two of the four functions that handle pinned items and missed
the other two. Both were found by accident, months apart. One catalog query over the twelve functions
touching that table would have shown all of them at once.

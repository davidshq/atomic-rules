---
number: 465
id: workflow/ask-when-a-request-leaves-a-product-choice-open
title: Ask when a request leaves a product choice open
kind: rule
summary: When a request is silent on a choice where either guess means rework (editable or display-only), ask before building; do not re-ask once stated.
scope: universal
applies_to: []
tags: [product, questions, scope]
params: {}
requires: []
conflicts: []
related:
  - workflow/removing-a-user-facing-control-needs-a-yes
  - workflow/design-docs-only-for-open-questions
enforced_by: []
status: draft
---

## Rule

- Some feature requests leave open a product decision where both answers are plausible and the wrong one
  means rework. Name those decisions for the project. When the user did not say, ask before
  implementing or fixing the design.
- When they choose the costlier answer, clarify its follow-on questions (which layouts, who may edit,
  which write path).
- Do not ask again when the request already answers it ("add a read-only X column").

## Why

Guessing either way creates rework. The two answers differ in cost: display-only ships fast, editable
needs pickers, permissions and a mutation path.

## Seen in practice

A new list column shipped display-only and then needed an editable follow-up.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/list-column-editability.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-07-20
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: list-column-editability entry
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0063-surface-changes-are-product-decisions.md
  locator: Decision
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/project-conventions.mdc
  locator: '"When multiple equally valid implementation paths exist"'
  origin: unknown
  backed_by: stated
```

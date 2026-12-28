---
number: 486
id: workflow/ask-before-removing-controls
title: Removing a user-facing control needs a yes and a callout
kind: rule
summary: Ask before removing any button, column, route, setting or keyboard path, unless asked this turn; list removals in a visible block, never buried.
scope: universal
applies_to: []
tags: [ui, consent, product]
params: {}
requires: []
conflicts: []
related:
  - workflow/preserve-behavior
  - workflow/ask-about-product-choices
enforced_by: []
status: draft
---

## Rule

- Removing a user-facing control is a product decision: a button, column, menu item, route, toolbar
  action, settings field or keyboard path. Ask first, unless the user clearly asked for that removal in
  this turn.
- A proposal, a UX review or a line in a task list is not consent. Neither is a replacement feature:
  "make the title a link" does not license deleting the Open button.
- Call removals out in chat in their own **Removals** block. Never leave them in a document, an
  "out of scope" list or the last bullet of a summary.
- After an approved removal, say what went and what replaced it, and update the manual test checklist.

## Why

A removal mentioned where nobody reads it is a removal nobody approved. The list of control kinds is
spelled out because "control" otherwise reads as "button".

## Seen in practice

An agent removed a control the user still wanted. The first fix, asking before removing, then failed
silently: removals were mentioned only in docs or at the end of a summary, where nobody read them, so the
callout half was added.

## In other rule sets

- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/.pi/prompts/deslop.md#L29) (part), in a prompt for simplifying code:
  "Before making any significant or potentially intentional removal, stop and ask the user for approval."

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/ui-removal-consent.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-07-11
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/ui-removal-consent-details.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: ui-removal-consent entry
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0063-surface-changes-are-product-decisions.md
  locator: Decision
  origin: unknown
  backed_by: stated
```

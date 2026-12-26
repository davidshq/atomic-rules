---
number: 256
id: sourcing/reproduce-a-mechanism-before-asserting-it
title: Reproduce a mechanism before asserting it
kind: rule
summary: Before a doc, decision record or comment names why something happens, reproduce it; if you cannot, write what was observed and call the cause unsettled.
scope: universal
applies_to: []
tags: [documentation, evidence, diagnosis]
params: {}
requires: []
conflicts: []
related:
  - sourcing/check-outside-facts-in-their-source
  - testing/confirm-a-red-before-blaming-the-code
  - database/migration-comments-state-the-decision
enforced_by: []
status: draft
---

## Rule

Before writing down a mechanism (why a query is slow, why a setting takes effect, what a tool does under
the hood) in a document, a decision record or a comment, reproduce it. If you cannot, write what was
observed and say that the cause is unsettled. Do not name a cause you have not seen.

## Why

A plausible explanation, once written, gets cited.

## Seen in practice

One paragraph of a decision record explaining a database setting was rewritten three times in one day,
as each confident explanation turned out wrong.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/verify-before-building.mdc
  locator: second paragraph
  origin: unknown
  backed_by: incident
  date: 2026-09-01
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: verify-before-building entry, also prevents
  origin: unknown
  backed_by: incident
```

---
id: meta/a-new-rule-replaces-or-tightens-an-old-one
title: A new rule replaces or tightens an old one
kind: rule
summary: 'Keep the rules file short: when adding a rule, first look for one it can replace or sharpen, instead of appending to the end.'
scope: universal
applies_to: []
tags: [rules-files, context-size]
params: {}
requires: []
conflicts: []
related:
  - meta/state-each-rule-once
  - meta/keep-a-rules-ledger
  - meta/place-each-convention-by-when-it-must-fire
enforced_by: []
status: draft
---

## Rule

Keep the rules file short. Before adding a rule, look for an existing one that it can replace, or
that a few words would make cover the new case. Append a new rule only when neither is possible.

## Why

Every rule is read in every session, and each one takes attention from the rest. A file that only
grows ends with rules that overlap, contradict each other and are skipped.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, last bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-27
```

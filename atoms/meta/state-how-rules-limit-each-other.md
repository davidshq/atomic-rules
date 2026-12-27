---
number: 179
id: meta/state-how-rules-limit-each-other
title: State how rules limit each other
kind: pattern
summary: Where two rules pull against each other, say in the rule's text which one yields and how far.
scope: universal
applies_to: []
tags: [structure, conflicts]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When a new rule overlaps an older one, write the relation into the rule: "This limits rules 9 and 10:
'rewritten when next edited' covers only the sentence being fixed", or "This is an exception to rule
14: removing it is not churn". Name the other rule by its number or title.

## Why

Two rules that both apply leave the agent to guess which one wins, and it guesses differently each
session. One sentence settles it where the reader will look.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/writing.md
  locator: rule 14 "This limits rules 9 and 10"; rule 19 "This is an exception to rule 14"
  origin: user
  backed_by: stated
  date: 2026-11-09
```

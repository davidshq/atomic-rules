---
number: 255
id: sourcing/follow-the-rule-and-ask-when-it-is-in-the-way
title: When a rule stands in the way, follow it and ask
kind: rule
summary: When a rule conflicts with what the user now asks or with the better design, keep to it, raise it, and do the work both answers share.
scope: universal
applies_to: []
tags: [rules, conflicts]
params: {}
requires: []
conflicts: []
related:
  - sourcing/agent-text-is-not-a-user-ruling
enforced_by: []
status: draft
---

## Rule

When a rule or an earlier decision stands against what the user now asks, or against the better
design, follow the rule and ask. Name the rule, its date and who made it, and say why it may not fit.
Do not drop the option silently, and do not override the rule. Meanwhile do the work that is the same
under either answer.

## Why

Both silent paths go wrong. Overriding the rule discards a decision the user made for reasons the
agent may not see. Obeying it without a word hides a better option from the one person who can change
the rule.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/sources.md
  locator: rule 15, last two bullets
  origin: user
  backed_by: stated
  date: 2026-11-13
```

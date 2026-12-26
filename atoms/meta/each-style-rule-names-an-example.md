---
number: 162
id: meta/each-style-rule-names-an-example
title: Each style rule names an example in the code
kind: pattern
summary: Each style rule names a file or class in the codebase that already follows it, so the reader has a model to copy.
scope: universal
applies_to: []
tags: [style, conventions, rules]
params: {}
requires: []
conflicts: []
related:
  - code/follow-an-existing-pattern-and-name-it
enforced_by: []
status: draft
---

## Rule

When you write a style or design rule for the project, name a place in the code that already follows
it. If no place does yet, the rule is a proposal: say so.

## Why

An abstract rule is read in many ways; an example settles what it means, and shows the rule is
followed and not only wished for.

## Notes

Added in review (2026-12-21), not in the source: that a rule with no example yet is a proposal, and the
Why.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/spec-driven-development/SKILL.md#L106) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: opening paragraph, "Each rule names a place in the code that already follows it"
  origin: user
  backed_by: stated
```

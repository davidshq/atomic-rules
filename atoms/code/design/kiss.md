---
number: 97
id: code/kiss
title: 'KISS: write code a reviewer understands on one reading'
kind: rule
summary: Prefer the obvious implementation; code a reviewer has to decode gets a simpler shape or a one-line reason, and comments explain why in plain words.
scope: universal
applies_to: []
tags: [readability, comments, review, simplicity]
params: {}
requires: []
conflicts: []
related:
  - code/mark-review-only-comments
enforced_by: []
status: draft
---

## Rule

Prefer the obvious implementation to a clever one. When a parser, a callback chain or a one-liner
needs decoding before a reviewer can tell what it does, give it a simpler shape; if it must stay as it
is, add a one-line comment saying why. Comments use plain words and explain why, not what.

## Why

Code is read many more times than it is written, and agents produce compact, clever code easily. A
reviewer who has to work out what a line does has less attention left for whether it is right.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md#L43)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/python-patterns/SKILL.md#L23)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/autoplan/shadow-decider.md#L38)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/code-simplifier/agents/code-simplifier.md#L35) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: section 9 (write code and comments a reviewer reads once), first two bullets
  origin: user
  backed_by: stated
```

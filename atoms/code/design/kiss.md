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

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: section 9 (write code and comments a reviewer reads once), first two bullets
  origin: user
  backed_by: stated
```

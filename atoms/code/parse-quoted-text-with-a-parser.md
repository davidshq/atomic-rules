---
id: code/parse-quoted-text-with-a-parser
title: Parse quoted text with a parser, not a pattern
kind: rule
summary: Read text that has quotes, escapes or comments with a real parser or one pass over the characters that tracks the quotes, never with patterns or cuts.
scope: universal
applies_to: []
tags: [parsing, configuration]
params: {}
requires: []
conflicts: []
related:
  - code/validate-data-where-it-enters
enforced_by: []
status: draft
---

## Rule

When the input can hold quotes, escapes or comments, use an existing parser for the format. If there
is none, go through the characters once and keep track of whether you are inside quotes and whether
the last character was an escape. Do not cut the line at the first `#` or `=`, or match quotes with
a regular expression, before the quotes are understood.

## Why

What a character means depends on what came before it. A pattern handles the examples it was written
for, and fails on a password with a `#` in it.

## Seen in practice

Settings whose quoted value held a `#` were cut at it, and then reported as a missing closing quote.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 10, Use Character-by-Character Parsing for Complex Syntax; Summary, item 48
  origin: unknown
  backed_by: incident
```

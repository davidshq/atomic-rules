---
number: 67
id: code/parse-quoted-text-with-a-parser
title: Parse quoted text with a parser, not a pattern
kind: rule
summary: Read a format with quotes or comments, such as `.env`, CSV or INI, with a parser; do not split lines at `#`, `=` or commas, which may be inside quotes.
scope: universal
applies_to: []
tags: [parsing, configuration]
params: {}
requires: []
conflicts: []
related:
  - code/validate-at-the-boundary
enforced_by: []
status: draft
---

## Rule

When you read a format that has quotes, escapes or comments, such as `.env`, CSV, INI or a command line,
use an existing parser for it. Do not split a line at `#`, `=` or a comma, or match the quotes with a
regular expression: the character may be inside quotes.

```
PASSWORD="abc#123"   # the first # belongs to the value
```

If there is no parser for the format, go through the characters once, and keep track of whether you are
inside quotes and whether the last character was an escape.

## Why

What a character means depends on what came before it. A pattern handles the examples it was written
for, and fails on a password with a `#` in it.

## Seen in practice

Settings whose quoted value held a `#` were cut at it, and then reported as a missing closing quote.

## Notes

Reworded in review (2026-12-23), with the formats and an example.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 10, Use Character-by-Character Parsing for Complex Syntax; Summary, item 48
  origin: unknown
  backed_by: incident
```

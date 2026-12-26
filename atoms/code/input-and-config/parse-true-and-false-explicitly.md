---
number: 68
id: code/parse-true-and-false-explicitly
title: Parse true and false explicitly
kind: rule
summary: 'Text from a form, an environment variable or a scraper is not a boolean: the string "false" counts as true; accept a fixed list of words.'
scope: universal
applies_to: []
tags: [input, configuration]
params: {}
requires: []
conflicts: []
related:
  - typescript/parse-numbers-strictly
  - code/validate-at-the-boundary
enforced_by: []
status: draft
---

## Rule

Convert a yes-or-no value that arrives as text with one shared helper that knows the accepted words,
such as `true`, `1`, `yes` and `false`, `0`, `no`. Never use the language's own truth test on it.
Missing stays missing (`null`), and does not become `false`. An unknown word is an error, or a
documented default.

## Why

In most languages every string that is not empty counts as true, `"false"` and `"0"` among them. A
switch that someone set to off is then on.

## Notes

The source turns an unknown word into `false`. Treating it as an error was added in extraction, to
match `typescript/parse-numbers-strictly`.

## Further reading

- [configparser](https://docs.python.org/3/library/configparser.html): why Python's parser has
  `getboolean`; `bool('False')` is true.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CODE_STANDARDS.md
  locator: Boolean-like values for PostgreSQL
  origin: unknown
  backed_by: stated
```

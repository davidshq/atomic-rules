---
number: 500
id: writing/ascii-only
title: Use only ASCII characters
kind: rule
summary: Write prose, chat and source files in ASCII characters only, except where the content itself needs others, such as names and quoted text.
scope: personal
applies_to: []
tags: [punctuation, style, encoding]
params: {}
requires: []
conflicts: []
related:
  - writing/one-spelling-variety-in-new-text
  - tooling/scan-for-stray-control-bytes
enforced_by: []
status: draft
---

## Rule

Use only ASCII characters in what you write: prose, chat, and source files, including identifiers,
comments and log messages. For example, write straight quotes, `-`, `...`, `->` and `<=`, and "in"
rather than `∈`.

Keep non-ASCII characters where the content needs them: people's names, quoted text, text in a
language that uses them, interface text where the project already uses them, and code or tests that
process such characters.

## Why

Non-ASCII characters are often hard to type, search for and diff, and some tools mangle them. Some are
invisible or look the same as an ASCII character, so a stray one in source can break code in a way that
is hard to see.

## Seen in practice

The user found curly quotes in a proposal and asked for plain characters only, then a membership symbol
in review text.

## Notes

This is the library owner's preference, so it is marked `personal`. Control bytes are ASCII, so this
rule does not cover them; `tooling/scan-for-stray-control-bytes` does.

Added in review (2026-12-22), not in the source: the ban on every non-ASCII character, source files
beyond their comments, the exceptions, and the second sentence of the Why. The source covers only
punctuation and mathematical symbols in prose.

## Further reading

- [Google JavaScript Style Guide](https://google.github.io/styleguide/jsguide.html): argues against it; a
  program that cannot handle other characters is broken and should be fixed.
- [Trojan Source](https://trojansource.codes/): invisible characters can make code do something other than
  what it shows.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/us-english-spelling.mdc
  locator: second paragraph
  origin: user
  backed_by: incident
  date: 2026-09-08
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: us-english-spelling entry, plain ASCII punctuation and math-as-prose
  origin: user
  backed_by: incident
  date: 2026-09-09
```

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

## In other rule sets

- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/AGENTS.md#L41) (part)
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-create-pr/SKILL.md#L85) (part)
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/nodejs-core/rules/documentation.md#L254) (part)
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/.github/pull_request_template.md#L19) (part)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/AGENTS.md#L50) (opposite): Unicode is fine in prose; only file, agent
  and command names must be ASCII.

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

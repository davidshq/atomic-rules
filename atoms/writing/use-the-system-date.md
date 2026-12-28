---
number: 506
id: writing/use-the-system-date
title: Take today's date from the system
kind: rule
summary: Use today's date, with its four-digit year, from the environment or the system clock for dates, examples and search ranges; never assume a year.
scope: universal
applies_to: []
tags: [dates, documentation, search]
params: {}
requires: []
conflicts: []
related:
  - docs/describe-the-present
enforced_by: []
status: draft
---

## Rule

For "last updated" fields, examples, fixtures and the year range of a web search, use today's date from
the environment you are given, or from `date +%Y-%m-%d`. Write the full four-digit year. Historical
documents keep the date they actually describe.

## Why

A model defaults to a year from its training data, so it writes past years into fresh documents and
searches for out-of-date results.

## Further reading

- [Claude's training data](https://support.claude.com/en/articles/8114494-how-up-to-date-is-claude-s-training-data):
  each model has a date after which it knows nothing.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/map-codebase.md#L295): "NEVER guess the date."
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/model-migration.md#L2394) (part), in a guide to changing models:
  "When the model has a search tool, also give it today's date"

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/use-system-date.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-06-17
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: use-system-date entry
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/ai-standards.mdc
  locator: Date and Time
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: CLAUDE.md
  locator: Before You Start, External docs
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/documenting-knowledge.mdc
  locator: first bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: .cursorrules
  locator: first bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/chatgpt-better
  commit: a4327bf3a35e
  path: .cursorrules
  locator: first bullet
  origin: user
  backed_by: stated
- repo: davidshq/iforgot2
  commit: 5772a58fa856
  path: .cursor/rules/general.mdc
  locator: last line
  origin: user
  backed_by: stated
- repo: o19s/hello-ltr
  commit: 39365b384377
  path: .cursorrules
  locator: '"Whenever providing hard-coded dates"'
  origin: user
  backed_by: stated
```

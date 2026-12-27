---
number: 503
id: writing/one-spelling-variety-in-new-text
title: One spelling variety in new text
kind: rule
summary: New prose, comments, identifiers and file names use one spelling variety; existing text is not swept, and copied text keeps its own.
scope: personal
applies_to: []
tags: [spelling, style]
params:
  variety: the spelling variety, with a few examples
requires: []
conflicts: []
related:
  - writing/smallest-diff-no-churn
  - writing/ascii-only
enforced_by: []
status: draft
---

## Rule

Use {{variety}} in new text. This covers new prose, comments, identifiers, messages and file names,
and any line already being edited for another reason. Do not sweep existing text to change its
spelling. Text copied from elsewhere (third-party files, licenses, recorded outputs) keeps its own
spelling.

Stored identifiers are where a wrong spelling costs most, because fixing one takes a migration. Applied
migrations keep their spelling; fix forward.

## Why

Mixed spelling in identifiers makes them hard to search for and to type. The limits matter as much as
the choice: a sweep creates a large diff for no gain, and respelling copied text falsifies it.

## Variants

The source uses American English ("license", "behavior", "color", "-ize").

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/writing.md
  locator: rule 9
  origin: user
  backed_by: stated
  date: 2026-10-28
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/us-english-spelling.mdc
  locator: first paragraph
  origin: unknown
  backed_by: stated
  date: 2026-06-22
- repo: davidshq/sumquest
  commit: c6fbe19cf27d
  path: CLAUDE.md
  locator: Spelling
  origin: unknown
  backed_by: stated
```

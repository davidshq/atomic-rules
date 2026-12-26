---
number: 502
id: writing/no-profanity
title: No profanity
kind: rule
summary: The agent uses no profanity anywhere, and removes it from the repo's own text when found, while copied text keeps its words.
scope: personal
applies_to: []
tags: [tone]
params: {}
requires: []
conflicts: []
related:
  - writing/smallest-diff-no-churn
enforced_by: []
status: reviewed
---

## Rule

Use no profanity: not in replies, documents, comments, identifiers, messages, commit messages or pull
requests. Profanity found in the repo's own text is removed. In a quote, replace the word with a plain
one so that the quote keeps its meaning. Removing it is not churn.

Text copied from elsewhere keeps its words: third-party code and recorded outputs. A string that only
happens to match, such as a word cut short by a formatting test, is not profanity.

## Why

A preference of the repo's owner about the tone of a public project.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/writing.md
  locator: rule 19
  origin: user
  backed_by: stated
  date: 2026-12-07
```

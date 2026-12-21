---
id: writing/plain-ascii-punctuation
title: Plain ASCII punctuation
kind: rule
summary: In prose the agent writes, use straight quotes, hyphens and three dots; no curly quotes, em or en dashes, ellipsis characters or math symbols as words.
scope: personal
applies_to: []
tags: [writing, punctuation, style]
params: {}
requires: []
conflicts: []
related: [writing/one-spelling-variety-in-new-text, tooling/scan-for-stray-control-bytes]
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/us-english-spelling.mdc
    locator: second paragraph
    origin: user
    backed_by: incident
    date: '2026-09-08'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: us-english-spelling entry, plain ASCII punctuation and math-as-prose
    origin: user
    backed_by: incident
    date: '2026-09-09'
---

## Rule

In prose you write, in documents, specs, comments and chat:

- use straight `"` and `'`, a hyphen `-` (or `--`), and `...`;
- do not use curly quotes, em or en dashes, or the single-character ellipsis;
- do not use mathematical symbols as words (`∈`, `→`, `≤`); write "in", "->", "<=".

## Why

The user found curly quotes in a proposal and asked for plain characters only, then a membership symbol
in review text. Typographic characters are hard to type, search for and diff, and some tools mangle them.

## Notes

This is the library owner's preference, so it is marked `personal`. Text quoted from elsewhere keeps its
own characters.

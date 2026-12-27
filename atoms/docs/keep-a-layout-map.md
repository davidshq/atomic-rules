---
number: 122
id: docs/keep-a-layout-map
title: Keep a map of where things are
kind: rule
summary: Maintain one document with a row per file or folder; read it when looking for something and update its row when something is added, moved or repurposed.
scope: universal
applies_to: []
tags: [layout, navigation]
params:
  layout_file: the path of the layout document
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Where things are: `{{layout_file}}`, one row per file or folder, with what it is for. Read it when
looking for something. Update its row in the same change when a file or folder is added, moved, or
changes purpose. If the project uses folders outside the repo (a sibling checkout, a shared data
directory), list them too.

## Why

Searching a large repo from scratch each session is slow and finds look-alikes. A maintained map is
one read, and it holds what a listing cannot: what each thing is for.

## Further reading

- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988): argues against overviews in the rules file. In
  this study they did not help agents, and rules files raised cost by over 20%.

## In other rule sets

- [ghostty-org/ghostty](../../research/65428--ghostty-org--ghostty--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: '"Layout"'
  origin: unknown
  backed_by: stated
```

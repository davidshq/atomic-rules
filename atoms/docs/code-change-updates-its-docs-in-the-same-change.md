---
id: docs/code-change-updates-its-docs-in-the-same-change
title: A code change updates the reference documentation in the same change
kind: rule
summary: A change that alters what the reference says edits the hand-written page in the same change; a staleness check cannot find wrong prose.
scope: universal
applies_to: []
tags:
- documentation
- reference
requires: []
conflicts: []
related: []
enforced_by: []
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 16
  origin: user
  backed_by: stated
  date: '2026-11-14'
---

## Rule

A code change updates the reference documentation in the same change. This holds for a direct change,
a planned change and a bug fix alike.

- When the change alters what the reference says, edit the hand-written page for it.
- Then regenerate the generated parts and run the documentation check.
- The check finds stale generated blocks and missing sources. It does not find prose that the change
  made wrong. So read the page of each thing the change touches.
- A planned change's task list names the pages it edits.

## Why

Documentation left for later is not written, and a passing "docs are up to date" check gives false
comfort: it compares generated text, not meaning.

## Seen in practice

The rule first asked for the page only in direct changes, and had to be widened to planned changes and
bug fixes.

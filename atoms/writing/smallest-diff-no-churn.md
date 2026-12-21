---
id: writing/smallest-diff-no-churn
title: Keep diffs small; do not churn
kind: rule
summary: Fix what is wrong or missing and leave correct text and surrounding code as they are, even where they could be better worded.
scope: universal
applies_to: []
tags:
- diffs
- editing
requires: []
conflicts: []
related: []
enforced_by: []
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/writing.md
  locator: rule 14
  origin: user
  backed_by: stated
  date: '2026-11-09'
---

## Rule

Updating a document means fixing what is wrong or missing. Correct text stays as it is, even if it
could be worded better. The goal is the smallest diff that makes the document right. A style rule that
says "apply when next edited" covers only the sentence being fixed, not its paragraph or section.

The same goes for code: change what the task needs, not the code around it.

## Why

The user reads and stages every changed line. A reworded paragraph costs them the same attention as a
real change and hides the real change among the noise.

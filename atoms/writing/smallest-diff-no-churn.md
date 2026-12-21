---
id: writing/smallest-diff-no-churn
title: Keep diffs small; do not churn
kind: rule
summary: Fix what is wrong or missing and leave correct text and surrounding code as they are, even where they could be better worded.
scope: universal
applies_to: []
tags: [diffs, editing]
params: {}
requires: []
conflicts: []
related: [workflow/ask-before-structural-churn, code/match-the-style-config-of-the-file]
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/writing.md
    locator: rule 14
    origin: user
    backed_by: stated
    date: 2026-11-09
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: AGENTS.md
    locator: Scope and change control, "Preserve existing and imported documentation wording and structure"
    origin: unknown
    backed_by: stated
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: AGENTS.md
    locator: Code Style, Agent checklist, opening paragraph
    origin: unknown
    backed_by: stated
---

## Rule

Updating a document means fixing what is wrong or missing. Correct text stays as it is, even if it
could be worded better. The goal is the smallest diff that makes the document right. A style rule that
says "apply when next edited" covers only the sentence being fixed, not its paragraph or section.

Preserve the wording and structure of existing documentation, including documentation imported from
elsewhere. Change it only for a factual correction, an update the task requires, or a rewrite the user
asked for. Do not condense, reorganize or restyle it to improve its presentation.

The same goes for code: change what the task needs, not the code around it. Where older code follows
an older style, write your new lines to the current one, and do not reformat the old lines to match.

## Why

The user reads and stages every changed line. A reworded paragraph costs them the same attention as a
real change and hides the real change among the noise.

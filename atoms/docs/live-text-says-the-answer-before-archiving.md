---
id: docs/live-text-says-the-answer-before-archiving
title: The live text says the answer before the question is archived
kind: rule
summary: Before an answered question or a finished step moves to the archive, write what it decided into the part of the live document it shapes.
scope: universal
applies_to: []
tags: [archive, documentation]
params:
  archive: 'where completed and superseded documents go: a folder, or a single file with a section per document'
requires: [docs/completed-work-moves-to-the-archive]
conflicts: []
related: []
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/documents.md
    locator: rule 7, "An answer moves only after the live text says it"
    origin: user
    backed_by: incident
    date: 2026-12-09
---

## Rule

Before an answered question or a finished step goes to the archive ({{archive}}), write what it decided
into the part of the document it shapes: the design, the plan, the order of steps. The archive keeps the
question and its history; the live document must still say what a reader needs. A line that only says
"answered, moved to the archive" is not enough.

## Why

Archiving moves the discussion and, with it, the conclusion. The live document then points at a place
that readers are told not to open.

## Seen in practice

Two answered questions of a design study were moved to the archive, leaving only such a line. The
study no longer said which of two mechanisms had been chosen or in which order two features came.

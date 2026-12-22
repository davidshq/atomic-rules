---
id: docs/completed-work-moves-to-the-archive
title: What is completed moves to the archive when it is completed
kind: rule
summary: A finished document, or the finished part of one, moves to an archive; only what is open or still in use stays in the live documents.
scope: universal
applies_to: []
tags: [archive, documentation]
params:
  archive: 'where completed and superseded documents go: a folder, or a single file with a section per document'
requires: []
conflicts: []
related: [docs/live-text-says-the-answer-before-archiving, docs/todo-files-hold-only-open-work]
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/documents.md
    locator: rule 7, "What is completed moves to the archive when it is completed"
    origin: user
    backed_by: stated
    date: 2026-11-13
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: AGENTS.md
    locator: Documentation, second bullet, "Archive completed plans only after their acceptance criteria pass"
    origin: unknown
    backed_by: stated
---

## Rule

When something is completed, move it to the archive, {{archive}}, then.

- **What moves:** a step or phase that is done, an answered question, a finished review's findings and
  its record of what was built, a measurement that only served a step now done.
- **What stays:** a step not done, a question not answered, a rule that new work still follows, a
  reference that describes the code as it is now.
- A plan counts as completed only once its acceptance criteria pass; do not archive it before.
- A document that is all completed moves whole, and its file is deleted. When only part is completed,
  that part moves, under the same headings, and each names the other at its top.
- Keep only what is still valuable: what was wrong, why, and what was done, with its commit. Cut text
  that only repeats another record.

## Why

Only what is relevant should be in view. A live folder where finished plans sit beside open ones makes
every reader, and every agent, sort them again.

## Variants

The source uses one archive file per repo, with each finished document as a section of it, because a
file per finished document multiplied the files.

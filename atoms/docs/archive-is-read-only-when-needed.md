---
number: 113
id: docs/archive-is-read-only-when-needed
title: The archive is read only when needed, and edited only with a yes
kind: rule
summary: Archived documents are not read to get oriented; open one only when pointed there, and ask before changing anything already archived.
scope: universal
applies_to: []
tags: [archive, context]
params:
  archive: 'where completed and superseded documents go: a folder, or a single file with a section per document'
requires: []
conflicts: []
related:
  - docs/completed-work-moves-to-the-archive
enforced_by: []
status: draft
---

## Rule

The archive, {{archive}}, is read only when needed: when a live document points there for a fact or a
reason the task needs, or when the user asks. Do not read it to get oriented. Avoid changing what is
already archived, even paths that are out of date; if a change seems needed, ask first. Adding a new
section when you archive finished work is not such a change.

## Why

An archive is mostly outcomes that are already recorded elsewhere. Reading it for orientation fills
the context with superseded text, and an agent then acts on what used to be true.

## Seen in practice

A studies folder held 32 documents, two thirds of them reviews whose outcomes were already in the
decision log.

## Notes

Added in review (2026-12-21), not in the source: asking before a change, in place of never editing. The
source froze only one folder of documents moved there whole; its other archives are files that gain
sections.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/documents.md
  locator: rule 7, first bullet
  origin: user
  backed_by: incident
  date: 2026-10-18
```

---
id: docs/archive-is-read-only-when-needed
title: The archive is read only when needed, and never edited
kind: rule
summary: Archived documents are not read to get oriented and are never edited; open one only when a live document points there or the user asks.
scope: universal
applies_to: []
tags: [archive, context]
params: {}
requires: []
conflicts: []
related: [docs/completed-work-moves-to-the-archive]
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/documents.md
    locator: rule 7, first bullet
    origin: user
    backed_by: incident
    date: 2026-10-18
---

## Rule

The archive folder is read only when needed: when a live document points there for a fact or a reason
the task needs, or when the user asks. Do not read it to get oriented. Never edit its files; paths
inside them may be out of date.

## Why

An archive is mostly outcomes that are already recorded elsewhere. Reading it for orientation fills
the context with superseded text, and an agent then acts on what used to be true.

## Seen in practice

A studies folder held 32 documents, two thirds of them reviews whose outcomes were already in the
decision log.

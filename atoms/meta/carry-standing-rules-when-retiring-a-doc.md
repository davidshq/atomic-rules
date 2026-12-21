---
id: meta/carry-standing-rules-when-retiring-a-doc
title: Carry standing rules over when retiring a doc or skill
kind: rule
summary: Before retiring or merging a skill or document, list the standing rules it holds and where each will go, and what you would drop; ask before editing.
scope: universal
applies_to: []
tags: [documentation, skills, consolidation]
params: {}
requires: []
conflicts: []
related: [docs/live-text-says-the-answer-before-archiving, docs/completed-work-moves-to-the-archive]
enforced_by: []
status: draft
sources:
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: AGENTS.md
    locator: Scope and change control, "When retiring or consolidating a skill or doc"
    origin: unknown
    backed_by: stated
---

## Rule

When a skill or document is retired or merged into another, every standing rule in it that still
applies must survive. Before editing anything, ask the user with:

- the rules you propose to carry over, and where each one will go;
- the content you propose to drop, as specific to work that is finished.

Make the edits only after the user agrees.

## Why

Documents written for one piece of work collect general rules along the way: a lesson from a failure,
a check that turned out to matter. When the work ends and the document goes, those rules go with it
unless someone picks them out. Asking first lets the user catch a rule the agent judged too specific.

## Seen in practice

When a migration's tooling and checklists were retired, the commit that did it was titled as
preserving the "standing manual-testing guidance" from them.

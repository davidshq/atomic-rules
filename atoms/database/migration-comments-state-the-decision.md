---
id: database/migration-comments-state-the-decision
title: Migration comments state the decision, not the story
kind: rule
summary: A comment in an immutable migration says why the statement is there and what breaks if changed; the discovery story goes in the dev log.
scope: universal
applies_to: []
tags: [migrations, comments, documentation]
params: {}
requires: []
conflicts: []
related:
  - database/migrations-harden-when-another-database-runs-them
  - docs/dev-log-only-what-changes-a-later-decision
  - code/written-to-be-read-once
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: Migration comments, decision not narrative
    origin: unknown
    backed_by: incident
    date: 2026-09-02
---

## Rule

- A comment in a migration answers "why is this statement here, and what breaks if I change it". It
  should read correctly years later with no memory of the week it was written.
- The story of how something was found (what was measured, what caught it, a pasted terminal session)
  goes in the maintainers' log; a standing decision goes in a decision record; the reasoning behind a
  check's exact shape goes beside the check, where it can still be edited.
- This is not a length limit. A comment longer than its statement is right when the statement looks like
  noise and would be deleted without it.

## Why

A migration cannot be edited once it has hardened, so a wrong claim in it is permanent. In the source, a
header stated that a keyword would not parse on the previous database version; it did, and a later
migration had to spend fifteen lines correcting the claim. A comment review found 224 comment lines
against 47 lines of SQL, mostly repeating the log.

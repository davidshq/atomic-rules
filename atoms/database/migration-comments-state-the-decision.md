---
number: 104
id: database/migration-comments-state-the-decision
title: Migration comments state the decision, not the story
kind: rule
summary: A comment in an immutable migration says why the statement is there and what breaks if changed; the discovery story goes in the dev log.
scope: universal
applies_to: []
tags: [migrations, comments, documentation]
params:
  dev_log: where maintainers record how things were found and measured
  decision_records: where standing decisions are recorded, such as ADRs or a decision log
requires: []
conflicts: []
related:
  - database/migrations-harden-when-another-database-runs-them
  - docs/dev-log-only-what-changes-a-later-decision
  - code/written-to-be-read-once
enforced_by: []
status: draft
---

## Rule

- A comment in a migration answers "why is this statement here, and what breaks if I change it". It
  should read correctly years later with no memory of the week it was written.
- The story of how something was found (what was measured, what caught it, a pasted terminal session)
  goes in {{dev_log}}; a standing decision goes in {{decision_records}}; the reasoning behind a
  check's exact shape goes beside the check, where it can still be edited.
- This is not a length limit. A comment longer than its statement is right when the statement looks like
  noise and would be deleted without it.

## Why

A hardened migration is edited, if at all, only in its comments, and with many tools not even there.
Treat a claim in it as permanent, and a story told there as one nobody will trim.

## Seen in practice

A migration header stated that a keyword would not parse on the previous database version; it did, and a
later migration had to spend fifteen lines correcting the claim. A comment review found 224 comment lines
against 47 lines of SQL, mostly repeating the log.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: Migration comments, decision not narrative
  origin: unknown
  backed_by: incident
  date: 2026-09-02
```

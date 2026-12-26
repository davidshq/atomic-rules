---
number: 121
id: docs/keep-a-dated-decision-log
title: Keep a dated decision log, and read it before changing direction
kind: rule
summary: Record each of the user's decisions as one dated row in a log, and read the log before changing direction, design or scope.
scope: universal
applies_to: []
tags: [decisions, records, adr]
params:
  decision_log: the path of the decision log
  decision_records: where standing decisions are recorded, such as ADRs or a decision log
requires: []
conflicts: []
related:
  - meta/rules-live-in-the-repo-not-agent-memory
enforced_by: []
status: draft
---

## Rule

The decision log is `{{decision_log}}`: one dated row per decision, oldest first. When the user
decides something, add a row there and put the details in the document the row names. Read the log
before changing direction, design or scope.

Before reopening a settled architectural question, read the decision records, {{decision_records}}: the
decision, the rejected alternatives and the recorded costs are usually already written down.

## Why

Decisions made in conversation are gone when the session ends, and the next session reopens them. The
log is short enough to scan and says where the reasoning is.

## Variants

The source keeps a second log for minor rows (how documents are arranged, a one-time exception) so
that the main log stays readable.

## Further reading

- [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions):
  the article that made such records common; a reversed decision stays, marked as superseded.

## In other rule sets

- [kentcdodds/kcd-skills](../../research/93--kentcdodds--kcd-skills--2026-12-23.md)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/documentation-and-adrs/SKILL.md#L287) (part)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/captain/templates/AGENTS.md#L41) (part)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/docs/contributor-standards.md#L63) (part)
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/improve-codebase-architecture/SKILL.md#L14) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: '"Read docs\DECISIONS.md before changing direction…" and "Project decisions"'
  origin: unknown
  backed_by: stated
  date: 2026-10-07
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: AGENTS.md
  locator: paragraph before Golden rules
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: docs/DEV-DECISIONS.md
  locator: 'whole file; v3.0.0: Changes we decided not to make'
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .cursor/rules/project-standards.mdc
  locator: Design and deferred work
  origin: unknown
  backed_by: stated
```

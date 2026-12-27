---
number: 477
id: workflow/keep-working-while-a-run-goes
title: A run does not stop the work beside it
kind: rule
summary: While a run goes on, keep working on what does not depend on it; wait only for what reads its result and for the files it still reads or writes.
scope: universal
applies_to: []
tags: [test-runs, parallel-work]
params: {}
requires: []
conflicts: []
related:
  - testing/no-heavy-work-beside-a-timed-run
enforced_by: []
status: draft
---

## Rule

While a run goes on, keep working: documents, records, the next task's code and its targeted tests.
Wait only for two things:

- **What reads the result**: the numbers the run reports, and a task's verification step.
- **The files the run still reads or writes.** A run on this checkout reads the working tree as it
  goes, so do not edit the files it builds or reads until it ends, and start no build beside it. A run
  on a copy or in another checkout touches nothing here.

Say which steps wait on the run and why. A file edited after the run read it is not covered by its
result: say so when handing it over.

## Why

Most of what surrounds a change needs no test result. Waiting for a 30-minute run before editing a
document the run never reads wastes those 30 minutes.

## Seen in practice

The edit of a status document was left until a coverage run ended, though only the run's numbers
depended on it.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/model-overlays/fable-5.md#L21) (part)
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/docs/engineering/research.md#L25) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"A run does not stop the work beside it"'
  origin: user
  backed_by: incident
  date: 2026-12-10
```

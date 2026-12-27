---
number: 135
id: docs/single-source-of-truth
title: 'Single source of truth: one home per kind of information'
kind: rule
summary: Decide where each kind of fact is written (decisions, measured results, where code lives, status) and write it only there.
scope: universal
applies_to: []
tags: [documentation, structure, duplication]
params: {}
requires: []
conflicts: []
related:
  - docs/keep-a-dated-decision-log
  - meta/state-each-rule-once
  - docs/changelog-entry-ships-with-the-change
enforced_by: []
status: draft
---

## Rule

Give each kind of information one home, and write it only there. For example:

- a decision: a row in the decision log, in the task where it is made;
- a measured fact: the test's recorded output, with one line saying what it shows;
- where the code of a design decision lives (package, module, function): the change's design document,
  and nowhere else;
- what may be used: the spec; how it is built: the design and the tasks;
- the next steps: the status file, updated in the change's closing task.

Then a README or overview describes only what is its own (a map, build commands) and does not
catalogue features.

A table of which document answers which question (what shipped, what to know before touching the code,
what to retest, why it was built this way, what is true now) lets each history stay single-purpose.

## Why

A fact written in two places is soon true in only one, and the reader cannot tell which. One home also
tells an agent where to look and where to write, so a fact is not added a third time.

## Further reading

- [Diataxis](https://diataxis.fr/): sorts documentation into four kinds, each with its own purpose.

## In other rule sets

- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/perfect-docs/SKILL.md#L22)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: openspec/config.yaml
  locator: rules.tasks and rules.design
  origin: unknown
  backed_by: stated
  date: 2026-10-16
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/changelog/README.md
  locator: Related histories
  origin: unknown
  backed_by: stated
```

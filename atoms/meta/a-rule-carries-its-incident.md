---
number: 159
id: meta/a-rule-carries-its-incident
title: A rule carries the incident that prompted it
kind: pattern
summary: Follow each rule with a short "Why" that names the specific failure it answers, with the date and what went wrong.
scope: universal
applies_to: []
tags: [provenance, rationale]
params: {}
requires: []
conflicts:
  - meta/state-the-rule-not-the-incident
  - meta/keep-a-rules-ledger
related:
  - meta/every-rule-records-who-and-when
enforced_by: []
status: draft
---

## Rule

When a rule is written because something went wrong, add a `*Why:*` paragraph under it that says what
happened: the date, what the agent did, what it cost, and what the user said about it. Keep the
specifics (the run took 24 minutes, the step only moved code). A rule with no incident behind it gets a
`*Why:*` with its reason instead.

## Why

A bare rule is followed to the letter and misapplied at its edges. The incident shows what the rule is
for, so that an agent can tell a case the rule was written for from one that only looks alike. It also
lets the user retire a rule once its cause is gone.

## In other rule sets

- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/prompt-audit.md#L229) (opposite): the rule stands alone, and the incident goes in the commit
  message.
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/write-skill/SKILL.md#L92) (opposite): the rule stands alone, and the incident goes in the commit
  message.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: the "*Why:*" paragraphs, e.g. working rules 20, 21, 23
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: the "*Why:*" paragraphs
  origin: unknown
  backed_by: stated
```

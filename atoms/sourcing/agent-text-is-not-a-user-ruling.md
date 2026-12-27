---
number: 250
id: sourcing/agent-text-is-not-a-user-ruling
title: What the agent wrote is not the user's ruling
kind: rule
summary: Before citing a record as a reason, check who decided it and that it is current; the agent's own earlier recommendation is never "what was decided".
scope: universal
applies_to: []
tags: [provenance, decisions]
params: {}
requires: []
conflicts: []
related:
  - meta/every-rule-records-who-and-when
  - sourcing/follow-the-rule-and-ask-when-it-is-in-the-way
enforced_by: []
status: draft
---

## Rule

Before giving a record as a reason, check who decided it. A line marked as the user's is the user's. A
recommendation, a review's view, an "as built" note or a README sentence that you wrote is not: say "I
wrote this on <date>", never "it was decided".

Check that the record is current. Read the repo it describes, its branch and its latest commits, not a
copy or a summary of it.

## Why

An agent writes a suggestion into a document in one session and reads it back as established fact in
the next. Its own guesses harden into constraints nobody chose.

## Seen in practice

The agent advised against a change because a port "changes as little as possible" and had "decided to
keep" a certain file. Both were its own words, from a README sentence and a study's recommendation,
and it had read a three-day-old copy of a repo that was by then being modernized.

## In other rule sets

- [garrytan/gstack](../../research/145557--garrytan--gstack--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/sources.md
  locator: rule 15, first two bullets
  origin: user
  backed_by: incident
  date: 2026-11-13
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Writing in the repo, "Do not paste subagent or persona output into the repo as fact"
  origin: unknown
  backed_by: stated
  date: 2026-09-23
```

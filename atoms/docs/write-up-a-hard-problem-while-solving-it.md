---
number: 138
id: docs/write-up-a-hard-problem-while-solving-it
title: Write up a hard problem while solving it
kind: rule
summary: Once a problem has taken three attempts, open a document for it and record each attempt, what it showed, and finally the cause and the fix.
scope: universal
applies_to: []
tags: [debugging, lessons]
params:
  problem_folder: where write-ups of hard problems are kept
requires: []
conflicts: []
related:
  - workflow/two-fix-rounds-then-rethink
  - sourcing/reproduce-a-mechanism-before-asserting-it
enforced_by: []
status: draft
---

## Rule

When a problem is not solved after three attempts, open a document for it,
`{{problem_folder}}/<date>_<problem>.md`, at that point and not after it is solved. Record what was
tried and why, what each attempt showed, dead ends included, and at the end the cause, the fix and
what to remember. Where the work is summarized elsewhere, link to it in one line.

## Why

Written during the search, the list of attempts keeps the agent from trying the same thing twice,
and it survives a compacted context or a new session. Written afterwards, it leaves out the dead
ends, which are what the next person would repeat.

## In other rule sets

- [EveryInc/compound-engineering-plugin](../../research/26547--EveryInc--compound-engineering-plugin--2026-12-23.md)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/shelved-attempt.md#L3) (part)

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: 'Tier 2: AgenticLogs/IndividualProblems/'
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .cursor/rules/qb64fresh-logging.mdc
  locator: Session start, item 4
  origin: unknown
  backed_by: stated
```

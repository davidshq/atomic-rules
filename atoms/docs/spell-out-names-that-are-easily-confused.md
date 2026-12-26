---
number: 136
id: docs/spell-out-names-that-are-easily-confused
title: Spell out names that are easily confused
kind: pattern
summary: 'When two resources have misleading names, put a table in the rules file: each name, what it holds, where it is defined, and the trap in words.'
scope: universal
applies_to: []
tags: [naming, databases, agents-md]
params: {}
requires: []
conflicts: []
related:
  - code/one-word-per-concept
enforced_by: []
status: draft
---

## Rule

When two databases, services, tables or modules have names that invite a mix-up, write a short
section in the rules file:

- a table with one row per name: what it is for, where it is defined, and what is in it;
- **the trap**, in words: which name suggests the wrong thing, and what it really is;
- a rule of thumb that maps the usual questions to the right one.

Add it the first time an agent or a person mixes them up. If renaming is cheap, rename instead.

## Why

A misleading name defeats careful reading: the agent finds the file it was looking for, by name, and
it is the wrong one. Documentation of each resource on its own does not help, because the reader
never learns that there are two.

## Seen in practice

A project had two databases, and three tables about reviews spread over them. The table whose name
suggested the reviews database was in the other one. Agents mixed them up repeatedly until the rules
file held the table and the trap.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: CLAUDE.md
  locator: Two databases, two table sets
  origin: unknown
  backed_by: incident
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/database-safety-local.mdc
  locator: Two databases, two table sets
  origin: unknown
  backed_by: incident
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Operations - Apple user reviews DB credentials are not the catalog
  origin: unknown
  backed_by: incident
```

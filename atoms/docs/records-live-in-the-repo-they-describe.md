---
number: 132
id: docs/records-live-in-the-repo-they-describe
title: Records live in the repo they describe
kind: rule
summary: When work spans several repos, a piece of work's plan, decisions, status and to-dos go in the repo it changes; only findings about another repo go there.
scope: universal
applies_to: []
tags: [multi-repo, records]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When a session works across several repos, each record goes in the repo it is about. The plan, the
decisions, the status, the to-do items and the someday ideas of work on repo B go in B's own
documents, even when the session started in repo A. What that work finds out about A (a bug, a test
case, a lesson) goes in A.

## Why

Someone who opens B later looks in B. Records kept in the repo where the agent happened to be sitting
are found by nobody, and they fill that repo with another project's history.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 2, "A game port's records go in the game's repo, not here"
  origin: user
  backed_by: stated
  date: 2026-11-06
```

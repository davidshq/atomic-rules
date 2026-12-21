---
id: meta/rules-live-in-the-repo-not-agent-memory
title: Rules live in the repo, not in the agent's memory
kind: rule
summary: Any rule, decision or fact worth keeping is written into the repo; the agent's private memory may hold a copy, never the only copy.
scope: universal
applies_to: []
tags:
- memory
- persistence
requires: []
conflicts: []
related:
- docs/keep-a-dated-decision-log
enforced_by: []
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: opening paragraph
  origin: unknown
  backed_by: stated
---

## Rule

Never save a rule, a decision or a fact worth keeping to your private memory only. Write it into the
repo: the rules file, the decision log, or the document it belongs to. Memory may hold a pointer or a
copy in addition.

## Why

Memory belongs to one agent on one machine. The repo is what the user reads and reviews, what the next
session and any other tool see, and what version control keeps. A rule that exists only in memory
cannot be reviewed, and is lost when the memory is.

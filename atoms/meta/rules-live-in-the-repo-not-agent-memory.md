---
number: 176
id: meta/rules-live-in-the-repo-not-agent-memory
title: Rules live in the repo, not in the agent's memory
kind: rule
summary: Any rule, decision or fact worth keeping is written into the repo; the agent's private memory may hold a copy, never the only copy.
scope: universal
applies_to: []
tags: [memory, persistence]
params: {}
requires: []
conflicts: []
related:
  - docs/keep-a-dated-decision-log
enforced_by: []
status: draft
---

## Rule

Never save a rule, a decision or a fact worth keeping to your private memory only. Write it into the
repo: the rules file, the decision log, or the document it belongs to. Memory may hold a pointer or a
copy in addition.

When the user corrects how you work in this repo, or a lesson turns up, fix it in the project file
it belongs to: the rules file, the skill's own file, the guide. A note in memory does not count as
the fix.

Session-only state, such as where a walk-through left off, may stay in memory alone. When something any
agent should follow is saved to memory, the memory entry is a pointer to the copy in the repo.

## Why

Memory belongs to one agent on one machine. The repo is what the user reads and reviews, what the next
session and any other tool see, and what version control keeps. A rule that exists only in memory
cannot be reviewed, and is lost when the memory is.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: opening paragraph
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Scope and change control, "Rules go in this repo, never only in agent memory"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: General Configuration / Execution, "When a correction or lesson applies…"
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/guidance-in-repo-not-memory.mdc
  locator: first paragraph
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0052-agent-rules-as-versioned-code.md
  locator: Incidents become rules, closing paragraph
  origin: unknown
  backed_by: stated
  date: 2026-06-14
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: CLAUDE.md
  locator: Before You Start, Document learnings in the repo
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Writing in the repo, first bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-23
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/documenting-knowledge.mdc
  locator: second bullet
  origin: unknown
  backed_by: stated
```

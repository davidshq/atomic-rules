---
number: 167
id: meta/human-guides-own-shared-conventions
title: Human guides own shared conventions; agent files hold agent rules
kind: pattern
summary: Development conventions live in the guides people read; the agent's rules files link to them and hold only rules about how the agent works.
scope: universal
applies_to: []
tags: [structure, agents-md, documentation]
params: {}
requires: []
conflicts: []
related:
  - meta/state-each-rule-once
  - meta/one-rules-file-imported-per-tool
enforced_by: []
status: draft
---

## Rule

Split the project's guidance by who it is for:

- **Shared development conventions** (how to run, test, structure and style the code) live in the
  guides written for people: the developer guide and topic guides under the docs folder. Those guides
  are authoritative.
- **Agent rules** (what the agent may do without asking, scope, approvals, recovery from failures)
  live in the agent's rules file and its skills.

The agent's files link to the human guides instead of restating them. Each human guide that has an
agent-only counterpart says so at its top, and links to it.

## Why

Conventions that live only in the agent's file are invisible to human contributors, and conventions
copied into both drift. With one authority per convention, a person and an agent working on the same
code follow the same rule.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Documentation, "Documentation audience and authority"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/screenshot_review.md
  locator: opening paragraph
  origin: unknown
  backed_by: stated
```

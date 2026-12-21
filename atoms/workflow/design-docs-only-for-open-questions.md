---
id: workflow/design-docs-only-for-open-questions
title: A design document only for a change that needs a design
kind: rule
summary: Write a proposal and design for a change with an open question, wide reach or a new mechanism; build a small settled change directly, with its usual records.
scope: universal
applies_to: []
tags:
- specs
- planning
requires: []
conflicts: []
related: []
enforced_by: []
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/openspec.md
  locator: rule 11
  origin: user
  backed_by: stated
  date: '2026-11-02'
---

## Rule

Use the full proposal, design and task list when a change has an open design question, spans several
packages or sessions, or adds a mechanism (a tool, a kind of test, a runtime part). Otherwise build
directly: one measured behavior, small code, no open question.

A direct change still gets its records: a row in the decision log; the merged spec edited in place, so
that it never says the opposite of the code; the reference documentation; and its tests.

## Why

A proposal, a design and a task list cost the user reading time. For a small change, the decision-log
row and the spec edit carry the same facts.

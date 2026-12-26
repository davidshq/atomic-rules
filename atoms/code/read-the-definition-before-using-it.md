---
number: 74
id: code/read-the-definition-before-using-it
title: Read the definition before using it
kind: rule
summary: Before writing code that depends on a type or function, open its definition and check names, arguments and ownership; do not write from memory.
scope: universal
applies_to: []
tags: [types, signatures, diagnosis]
params: {}
requires: []
conflicts: []
related:
  - meta/load-key-definitions-at-session-start
  - code/reuse-the-helper-that-exists
  - sourcing/check-outside-facts-in-their-source
enforced_by: []
status: draft
---

## Rule

Before writing code that uses a type, function or module of this project, open its definition. Check
the exact names, the order and number of the arguments, what is optional, and who owns the data. Do
not infer them from the name or from a similar project.

When you change a signature, find every call and update it. In a language that does not check calls,
a missing argument is not reported.

## Why

Code written against an assumed interface fails all at once and in many places in a compiled
language. In a scripting language it runs, with the wrong value in the wrong argument.

## Seen in practice

A parser was written on the assumption that a token type borrowed its data. It owned it, and the
first build gave more than 34 errors. In a shell project, a call that left out one argument ran
without any error.

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: Common Pitfalls, "API assumptions"
  origin: unknown
  backed_by: incident
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .cursor/rules/qb64fresh-rust-patterns.mdc
  locator: last paragraph
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 3, Verify Function Signatures Match Calls
  origin: unknown
  backed_by: incident
  date: 2026-01-04
```

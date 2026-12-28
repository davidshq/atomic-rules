---
number: 74
id: code/read-the-definition-first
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
  - code/reuse-existing-helpers
  - sourcing/check-outside-facts
enforced_by: []
status: draft
---

## Rule

Before writing code that uses a type, function or module of this project, open its definition. Check
the exact names, the order and number of the arguments, what is optional, and who owns the data. Do
not infer them from the name or from a similar project. For a dependency, open the installed version's
types or source, not a memory of another version.

When you change a signature, find every call and update it. In a language that does not check calls,
a missing argument is not reported.

## Why

Code written against an assumed interface fails all at once and in many places in a compiled
language. In a scripting language it runs, with the wrong value in the wrong argument.

## Seen in practice

A parser was written on the assumption that a token type borrowed its data. It owned it, and the
first build gave more than 34 errors. In a shell project, a call that left out one argument ran
without any error.

## Notes

Added in review (2026-12-27), not in the sources: the sentence on dependencies.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/context-engineering/SKILL.md#L98): "Read any type definitions or interfaces involved"
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/core-tools/bmad-review/references/lens-edge-case-hunter.md#L22): "read the callee's declaration and check the call against it"
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/AGENTS.md#L24) (part): "Check node_modules for external API types; don't guess."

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

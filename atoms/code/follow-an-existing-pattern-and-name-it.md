---
number: 44
id: code/follow-an-existing-pattern-and-name-it
title: Follow an existing pattern, and name it
kind: rule
summary: Build new code in the shape of code the project already has, and name the file or class being followed; propose a new pattern only when none fits.
scope: universal
applies_to: []
tags: [consistency, design, style]
params: {}
requires: []
conflicts: []
related:
  - code/reuse-the-helper-that-exists
  - meta/each-style-rule-names-an-example
  - code/style-from-config-then-guidelines-then-code
enforced_by: []
status: draft
---

## Rule

Before introducing a structure, find where the project already solves a similar problem, and follow
that shape. If it solves it in more than one way, follow the newest or the one its docs recommend, not
one marked deprecated or being migrated away from; if you cannot tell, ask. In a design or a summary
of the change, name the file or class you followed. Introduce a new pattern only when none fits, and
say why.

## Why

Naming the model makes the choice checkable: the reviewer can open it and see whether the new code
really matches. A codebase where each change brings its own pattern ends up with one of everything.

## Notes

Added in review (2026-12-21), not in the source: which pattern to follow when the project has more than
one.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: rules.design, first rule
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: opening paragraph, "Each rule names a place in the code that already follows it"
  origin: user
  backed_by: stated
```

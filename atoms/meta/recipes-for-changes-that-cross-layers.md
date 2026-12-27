---
number: 174
id: meta/recipes-for-changes-that-cross-layers
title: Keep a recipe for each change that crosses layers
kind: pattern
summary: For a kind of change made again and again through several layers, list in the agent docs every place to edit, in order.
scope: universal
applies_to: []
tags: [checklists, architecture]
params: {}
requires: []
conflicts: []
related:
  - meta/place-each-convention-by-when-it-must-fire
  - docs/keep-a-layout-map
enforced_by: []
status: draft
---

## Rule

For each kind of change that recurs and touches several layers (a new field, a new setting, a new
language feature), the agent documentation holds a short numbered recipe: each layer in order, the
file, and what to add there, ending with the test. The agent follows it and updates it when a layer
is added or moved.

## Why

The compiler and the tests find some forgotten layers, but not all: a field that is never saved, a
setting without a default. The steps are the same each time, so they are worth writing down once.

## Variants

A compiler's recipe for a new language feature: syntax tree, parser, typed form, checker, code
generator. A browser extension's recipe for a new record field: schema migration, format converter,
validation, interface, unit test.

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: Adding a New Language Feature
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .cursor/rules/qb64fresh-compiler-knowledge.mdc
  locator: Adding a language feature
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .github/copilot-instructions.md
  locator: Common Development Patterns
  origin: unknown
  backed_by: stated
```

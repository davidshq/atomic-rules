---
number: 88
id: code/single-source-for-shared-values
title: 'Single source of truth for shared values: one constant that both layers read'
kind: rule
summary: When one layer validates a set of values and another renders or offers them, both read a single constant so the two cannot drift apart.
scope: universal
applies_to: []
tags: [constants, validation, consistency]
params: {}
requires: []
conflicts: []
related:
  - testing/drift-checks-read-both-sides
  - testing/shared-fixture-for-cross-language-contracts
  - code/centralize-shared-copy-not-every-label
enforced_by: []
status: draft
---

## Rule

When a set of values is checked in one place and listed in another (a controller validates the allowed
kinds and a view renders a select of them; a backend accepts a set of states and a frontend offers
them), define the set once and have both read it. When the two layers are in different languages,
generate one side from the other, or add a check that reads both and fails when they differ.

## Why

Two copies of a list drift. The usual result is an option the form offers that the server rejects, or
a value the server accepts that the form can never send.

## Notes

Added in review (2026-12-21), not in the source: the sentence on layers in different languages.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/references/common-bug-patterns.md#L34) (part)
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/typescript-magician/rules/as-const-typeof.md#L12) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: 7. One constant for values the controller and view share
  origin: user
  backed_by: stated
```

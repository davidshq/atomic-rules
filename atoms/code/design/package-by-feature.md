---
number: 46
id: code/package-by-feature
title: 'Package by feature: split a large module by subject, not by kind'
kind: rule
summary: Split a large module by the subject it deals with (graphics, files, audio), not by technical kind, so that one feature's code sits in one file.
scope: personal
applies_to: []
tags: [structure, cohesion]
params: {}
requires: []
conflicts: []
related:
  - code/single-responsibility
  - code/follow-an-existing-pattern-and-name-it
enforced_by: []
status: draft
---

## Rule

When you split a file that has grown too large, cut along the features a user would name. Do not cut
by technical kind, such as all the types in one file and all the handlers in another. The shared
basics get a module of their own, and one short file sends each case to the right module.

## Why

A change usually concerns one feature. Grouped by feature, it touches one file, and whoever reads it
needs to load only that one.

## Notes

`personal`, because many frameworks expect folders by kind. There, follow the framework.

## In other rule sets

- [affaan-m/ECC](../../../research/327469--affaan-m--ECC--2026-12-23.md)
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md#L29) (part)

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/adrs/ADR-0010-parser-modularization.md
  locator: Decision
  origin: unknown
  backed_by: stated
```

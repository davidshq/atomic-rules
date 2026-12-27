---
number: 242
id: safety/reference-clones-are-read-only
title: A reference clone is read-only
kind: rule
summary: A clone kept beside the project as a reference or a fixed comparison target is never modified; notes about it go in this project.
scope: universal
applies_to: []
tags: [reference, upstream]
params:
  reference_clones: the folders that are reference clones, and what each is pinned to
requires: []
conflicts: []
related: []
enforced_by:
  - safety/refuse-writes-to-read-only-paths
status: draft
---

## Rule

These folders are read-only reference clones: {{reference_clones}}. Do not modify them: no edits, no
builds that write into them, no checkouts of another commit. Notes and studies about what they contain
go in this project's own documents. A clone that follows the other project's latest state is updated
by pulling, and changed in no other way.

## Why

A comparison target is only useful while it stays exactly at the commit that was agreed. One stray
edit or checkout, and every later comparison is against something nobody chose.

## In other rule sets

- [mitsuhiko/agent-stuff](../../research/3270--mitsuhiko--agent-stuff--2026-12-23.md)
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/docs/cli.md#L382) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 2, the reference clone bullets
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .cursor/rules/qb64fresh-core.mdc
  locator: Directory context
  origin: unknown
  backed_by: stated
```

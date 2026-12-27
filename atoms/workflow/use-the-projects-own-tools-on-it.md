---
number: 498
id: workflow/use-the-projects-own-tools-on-it
title: Use the project's own tools while working on it
kind: rule
summary: When the project ships a formatter, linter, debugger or similar tool, use that tool in the work on the project, and report where it falls short.
scope: universal
applies_to: []
tags: [dogfooding]
params: {}
requires: []
conflicts: []
related:
  - workflow/check-the-existing-tool-before-building-a-new-check
enforced_by: []
status: draft
---

## Rule

When the project builds a tool that can do a step of the work (its own formatter, linter, debugger
or command line), use it for that step instead of an outside one. When it falls short, report that
as a finding about the tool.

## Why

Real use finds the faults that tests do not, and the agent works on the project more often than
anyone else does.

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: Tooling, second bullet
  origin: unknown
  backed_by: stated
```

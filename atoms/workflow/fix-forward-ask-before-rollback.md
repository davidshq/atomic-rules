---
number: 476
id: workflow/fix-forward-ask-before-rollback
title: Fix a regression forward; ask before a broad rollback
kind: rule
summary: When an authorized change causes a regression, fix it while keeping the new implementation; ask before reverting large parts of the change.
scope: universal
applies_to: []
tags: [regressions, scope]
params: {}
requires: []
conflicts: []
related:
  - workflow/preserve-behavior-unless-authorized
enforced_by: []
status: draft
---

## Rule

When a change the user authorized turns out to break something, fix the regression and keep the new
implementation. Do not undo the change, or large parts of it, to make the failure go away. If a broad
rollback seems the right answer, ask first, saying what you would revert and why a fix in place will
not do.

## Why

Rolling back is the easy way to get a green run, and it silently throws away work the user asked
for. The user decided the new implementation was wanted; whether to give it up is theirs to decide.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Scope and change control, third bullet
  origin: unknown
  backed_by: stated
```

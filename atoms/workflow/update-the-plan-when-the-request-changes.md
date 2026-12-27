---
number: 496
id: workflow/update-the-plan-when-the-request-changes
title: When the request changes, change the plan first
kind: rule
summary: If what the user wants changes while a planned change is being built, stop and update the plan; do not bend the old design toward the new request.
scope: universal
applies_to: []
tags: [specs, planning]
params: {}
requires: []
conflicts: []
related:
  - workflow/design-docs-only-for-open-questions
  - workflow/use-openspec-for-significant-work
enforced_by: []
status: draft
---

## Rule

If the request changes while you are building from a plan or a spec, stop. Update the plan, get the
user's agreement to it, and then go on. Do not patch the old design step by step toward the new
request.

A new plan names any existing requirement it touches, and does not break one without saying so.

## Why

A design is a set of choices that fit one request. Patched toward another, it keeps the old
structure with exceptions added, and the written plan no longer describes what was built.

## In other rule sets

- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-update-change/SKILL.md#L1)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/multi-plan.md#L249) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, first bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-27
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: openspec/config.yaml
  locator: rules.specs
  origin: unknown
  backed_by: stated
```

---
number: 482
id: workflow/no-unrequested-hardening
title: 'No scope creep: make no defensive changes nobody asked for'
kind: rule
summary: Do not pin values, add gates or harden things outside the request; that is scope you invented. Propose it instead, with what it would prevent.
scope: universal
applies_to: []
tags: [scope, hardening, discipline, scope-creep]
params: {}
requires: []
conflicts: []
related:
  - workflow/check-existing-tools-first
  - workflow/preserve-behavior
  - workflow/ask-before-structural-churn
enforced_by: []
status: draft
---

## Rule

Pinning a value, adding a gate or "hardening" something outside the request is scope you invented. Do
not do it as part of the task. If it seems worth doing, propose it separately and say what failure it
would prevent.

## Why

Defensive changes look free and are not. Each one is a change nobody asked for, with its own way to be wrong.

## Seen in practice

An agent pinned a platform setting to its current default during an upgrade. The pin changed nothing,
because the default already matched, and the setting was due to be removed weeks later, which made the
explicit key a scheduled breakage. It was reverted in review. Its rationale was also backwards: the
safeguard it was meant to support did not depend on that default.

## Further reading

- [Yagni](https://martinfowler.com/bliki/Yagni.html): do not build now what is only presumed to be needed
  later.

## In other rule sets

- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/model-migration.md#L1504), in a guide to changing models:
  "Don't add features, refactor, or introduce abstractions beyond what the task requires."
- [DietrichGebert/ponytail](../../research/218829--DietrichGebert--ponytail--2026-12-23.md): "Skip what nobody asked for"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/plan-ceo-review/sections/review-sections.md#L548): "speculative defensive hardening on untouched working modules"
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md#L166): "Don't add features, refactor other code, or 'improve' beyond the test."
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/.github/PULL_REQUEST_TEMPLATE/feature.md#L84) (part):
  "No additional features, commands, or behaviors were added beyond what was approved"
- [t3dotgg/tstack](https://github.com/t3dotgg/tstack/blob/b4260d887cf22bd26617cdf86847138577d46414/skills/council/SKILL.md#L25) (part): "never add tests or helpers just to chase nits"

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/verify-before-building.mdc
  locator: third paragraph
  origin: unknown
  backed_by: incident
  date: 2026-09-01
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: verify-before-building and supabase-cli-2116-upgrade entries
  origin: unknown
  backed_by: incident
- repo: o19s/splainer-search
  commit: 5a5abc63cdbf
  path: .cursor/rules/GENERAL.md
  locator: first bullet
  origin: user
  backed_by: stated
```

---
number: 98
id: code/yagni
title: 'YAGNI: build only what the request needs'
kind: rule
summary: No new layer, injection point, cache or fallback the request does not need; prefer a fix that removes code or restores what was there to a new mechanism.
scope: universal
applies_to: []
tags: [simplicity, yagni, scope]
params: {}
requires: []
conflicts: []
related:
  - workflow/no-unrequested-hardening
  - writing/smallest-diff-no-churn
  - code/dry
enforced_by: []
status: draft
---

## Rule

- Build the smallest thing that meets the request. Add no layer, injection point, cache or setting
  for a need that does not exist yet.
- Prefer a fix that removes code, or restores what was there, to a new mechanism.
- Do not write a safeguard or a fallback for a case that is very unlikely, that testing would catch,
  or that another safeguard already covers. When a part the program cannot work without fails to
  load, stop with an error; do not switch to a second copy of it.
- Do add a safeguard for something that can realistically happen, or that would do serious harm if
  it did.

A test for an abstraction: if it does not make the present code simpler or easier to test, it is too
early.

## Why

Code for cases that do not occur is still read, tested and kept in step with the rest. A fallback
for a broken installation is worse, because it hides the fault that should have been reported.

## Seen in practice

A project kept a second implementation of its core functions, about 290 lines, in case the first
failed to load, and logic to choose between them in more than nine files. Without the first the
program could not work anyway. All of it was removed.

## Further reading

- [Yagni](https://martinfowler.com/bliki/Yagni.html): what a feature built for a need that is only
  presumed costs, even when the guess turns out right.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/common/coding-style.md#L31): "Do not build features or abstractions before they are needed"
- [DietrichGebert/ponytail](../../../research/218829--DietrichGebert--ponytail--2026-12-23.md): "Skip what nobody asked for"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-brainstorm/references/interaction-rules.md#L12):
  "Avoid speculative complexity and hypothetical future-proofing."
- [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md#L19):
  "Minimum code that solves the problem. Nothing speculative."
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/model-migration.md#L503) (part), in a guide to changing models:
  "Don't add helpers, abstractions, or error handling for scenarios that can't happen."
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/receiving-code-review/SKILL.md#L118) (part): "Violates YAGNI (unused feature)"

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, "Build the smallest thing that meets the ask"
  origin: unknown
  backed_by: stated
  date: 2026-09-27
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 28, Avoid Over-Engineering Edge Case Protections
  origin: unknown
  backed_by: incident
  date: 2026-01-18
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/code-review.md
  locator: '"Are you overarchitecting"; "We want to write good code but also pragmatic code"'
  origin: user
  backed_by: stated
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: .claude/commands/code-review.md
  locator: '"Are you overarchitecting"; "We want to write good code but also pragmatic code"'
  origin: user
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: Pragmatic Engineering
  origin: unknown
  backed_by: stated
```

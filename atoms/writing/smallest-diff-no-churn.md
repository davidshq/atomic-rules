---
number: 505
id: writing/smallest-diff-no-churn
title: Keep diffs small; do not churn
kind: rule
summary: Fix what is wrong or missing and leave correct text and surrounding code as they are, even where they could be better worded.
scope: universal
applies_to: []
tags: [diffs, editing]
params: {}
requires: []
conflicts: []
related:
  - workflow/ask-before-structural-churn
  - code/style-from-config-then-guidelines-then-code
enforced_by: []
status: draft
---

## Rule

Updating a document means fixing what is wrong or missing. Correct text stays as it is, even if it
could be worded better. The goal is the smallest diff that makes the document right. A style rule that
says "apply when next edited" covers only the sentence being fixed, not its paragraph or section.

Preserve the wording and structure of existing documentation, including documentation imported from
elsewhere. Change it only for a factual correction, an update the task requires, or a rewrite the user
asked for. Do not condense, reorganize or restyle it to improve its presentation.

The same goes for code: change what the task needs, not the code around it, and do not reformat lines
the task did not need to change.

## Why

The user reads and stages every changed line. A reworded paragraph costs them the same attention as a
real change and hides the real change among the noise.

## In other rule sets

- [addyosmani/agent-skills](../../research/126488--addyosmani--agent-skills--2026-12-23.md): "Touch only what you are asked to"
- [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md#L34): "Don't 'improve' adjacent code, comments, or formatting."
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/AGENTS.md#L32): "with no unrelated refactors, renames or reformatting"
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/build-fix.md#L66) (part): "Prefer minimal diffs over refactoring."

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/writing.md
  locator: rule 14
  origin: user
  backed_by: stated
  date: 2026-11-09
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Scope and change control, "Preserve existing and imported documentation wording and structure"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code Style, Agent checklist, opening paragraph
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/minimize-churn.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/code-patterns.mdc
  locator: last bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/garden
  commit: 1aa574318178
  path: content/AGENTS.md
  locator: third bullet
  origin: unknown
  backed_by: stated
```

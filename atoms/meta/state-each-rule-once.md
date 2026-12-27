---
number: 178
id: meta/state-each-rule-once
title: 'Single source of truth for rules: state each once, and link to it elsewhere'
kind: rule
summary: Before adding a rule, search the existing rules files and guides; if it is there, link to it, and if it is not, write it in one place only.
scope: universal
applies_to: []
tags: [structure, duplication, planning, context-size]
params: {}
requires: []
conflicts: []
related:
  - meta/human-guides-own-shared-conventions
  - docs/single-source-of-truth
  - meta/keep-a-rules-ledger
  - meta/place-each-convention-by-when-it-must-fire
enforced_by: []
status: draft
---

## Rule

Before adding a rule to any rules file, skill, guide or tool config, search the existing ones for it.

- If it is already stated, link to that place instead of writing it again. Extend the original if the
  new case needs more.
- Keep the rules file short. If the new rule can replace an existing one, or a few words would make an
  existing one cover the new case, do that. Append a new rule only when neither is possible.
- If it is new, write it in the one place it belongs, and link to it from anywhere else that needs it.
- A file that points at others for its rules says which one wins when they disagree.
- A plan or a task list does not restate the standing rules, such as the testing cadence or the git rules.
  It names the rules file in one line at most, and says only what this change does differently.

## Why

Two copies of a rule drift apart as each is edited on its own, and an agent follows whichever copy it
happened to read. One copy has one place to review and one place to fix. In
a plan, restated rules also bury the few things specific to the change. Every rule is also read in every
session, so a file that only grows ends with rules that overlap, contradict each other and are skipped.

## Notes

Merged in review (2026-12-22): `meta/plans-name-standing-rules-once` was folded into this atom.

Merged in review (2026-12-23): `meta/a-new-rule-replaces-or-tightens-an-old-one` was folded into this
atom.

## Further reading

- [Memory](https://code.claude.com/docs/en/memory): keep the file under 200 lines, and free of rules that
  contradict each other.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/living-docs-governance/SKILL.md#L50)
- [mattpocock/skills](../../research/356190--mattpocock--skills--2026-12-23.md)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/AGENTS.md#L93) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Scope and change control, "Check the existing rules first so each rule is stated once"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: header comment and context, "link to them rather than restating them here"
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: openspec/config.yaml
  locator: rules.tasks, first entry
  origin: unknown
  backed_by: stated
  date: 2026-10-16
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, last bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-27
```

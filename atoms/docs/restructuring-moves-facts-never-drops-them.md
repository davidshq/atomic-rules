---
number: 134
id: docs/restructuring-moves-facts-never-drops-them
title: Restructuring a document moves facts, never drops them
kind: rule
summary: When condensing or reorganizing a document, move every route, setting, limit and caveat to its new place; check the old text against the new before finishing.
scope: universal
applies_to: []
tags: [editing, refactoring]
params: {}
requires: []
conflicts: []
related:
  - meta/carry-standing-rules-when-retiring-a-doc
  - writing/smallest-diff-no-churn
enforced_by: []
status: draft
---

## Rule

When you reorganize, split or shorten a document, every concrete fact in it survives: routes,
setting names, commands, limits, caveats. Move them; do not delete them, and do not replace them
with a vaguer sentence. Behavior too subtle for one line gets a pointer to the code, not a
simplified claim that is false.

Before finishing, go through the removed lines of the diff and find where each fact now stands. List
any you dropped on purpose, with the reason.

## Why

A shorter document reads better, and the loss does not show: nobody notices a missing caveat until
they needed it. Agents asked to tidy a document tend to summarize, and a summary keeps the topic and
loses the setting's name.

## Notes

Added here, not in the source: the check over the removed lines.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/.agents/skills/ce-skill-work/references/edit-skill.md#L54)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/documentation-standards.mdc
  locator: Long documentation, third bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/dos-and-donts-standards.mdc
  locator: Don't, replace accurate docs with vague prose
  origin: unknown
  backed_by: stated
```

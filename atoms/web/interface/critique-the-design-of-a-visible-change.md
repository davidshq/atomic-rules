---
number: 421
id: web/critique-the-design-of-a-visible-change
title: Critique the design of a visible change
kind: rule
summary: After a visible change, run a design critique on its screenshot and report what was fixed and what was left, before calling the work done.
scope: universal
applies_to: []
tags: [ui, design, review, screenshots]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-ui-changes-with-screenshots
  - web/design-tokens-not-literals
enforced_by: []
status: draft
---

## Rule

After a user-visible change, run a design critique on its screenshot and report the findings in chat:
what you fixed, what you left, and why. Do this before calling the work done. A screenshot checked only
for breakage is not a review.

## Why

A change can work and still look wrong: off-scale text, a cramped target, a color that fails in one
theme. Proving that it works does not look for any of that.

## Variants

The source runs a `design-critique` skill on the screenshot.

## Notes

Added in review (2026-12-22), not in the source: the Why.

## In other rule sets

- [anthropics/skills](../../../research/211291--anthropics--skills--2026-12-23.md)
- [Leonxlnx/taste-skill](../../../research/132901--Leonxlnx--taste-skill--2026-12-23.md)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/stack/CLAUDE.md#L41)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/design-system.mdc
  locator: After a visible UI change paragraph, critique sentences
  origin: user
  backed_by: incident
  date: 2026-11-02
```

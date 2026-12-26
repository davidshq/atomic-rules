---
number: 431
id: web/headings-do-not-skip-levels
title: Headings do not skip levels
kind: rule
summary: Give each view one main heading and nest the rest without gaps; choose the level by structure, and set the size with a style.
scope: stack
applies_to: [web]
tags: [accessibility, html]
params: {}
requires: []
conflicts: []
related:
  - web/the-page-title-names-the-view
  - web/native-elements-before-aria
enforced_by: []
status: draft
---

## Rule

A view has one `h1`, its title. A section inside it is an `h2`, a part of that an `h3`, and no level
is left out on the way down. Never pick a level because of its size: change the size with a class.

## Why

People who use a screen reader move through a page by its headings. A gap sounds like a section that
they missed.

## Further reading

- [W3C tutorial: Headings](https://www.w3.org/WAI/tutorials/page-structure/headings/): avoid skipping levels on
  the way down; closing several levels at once is fine.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/frontend-ui-engineering/SKILL.md#L172)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/seo/SKILL.md#L82)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/design-lint.md#L294)
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/references/system.md#L224)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/templates/base/quick-reference.md#L68)
- [pbakaus/impeccable](../../../research/130167--pbakaus--impeccable--2026-12-23.md)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/heading-hierarchy/SKILL.md#L30)
- [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice/blob/dbe0183e0a6aedd34db44ec1bcd9a458644e6b62/.claude/rules/markdown-docs.md#L27) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Logical Levels; Typically One Main Title, No Skipped Levels
  origin: unknown
  backed_by: stated
```

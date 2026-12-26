---
number: 412
id: web/a-skip-link-comes-first
title: A skip link comes first
kind: rule
summary: Make the first focusable element a link to the main content, hidden until it has the focus, on every page with a repeated header or menu.
scope: stack
applies_to: [web]
tags: [accessibility, keyboard]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
  - web/native-elements-before-aria
enforced_by: []
status: draft
---

## Rule

In the shared page layout, the first element that takes the focus is a link such as "Skip to main
content". It points at the `id` of the `main` element, and becomes visible when it has the focus.

## Why

Without it, a person who uses the keyboard tabs through the whole header and menu again on every
page.

## Further reading

- [WCAG technique G1](https://www.w3.org/WAI/WCAG22/Techniques/general/G1): a link at the top of each page
  to the main content is a sufficient way to meet "Bypass Blocks".
- [WebAIM: Skip Navigation Links](https://webaim.org/techniques/skipnav/): who needs the link, and why.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/accessibility-checklist.md#L21)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/design-lint.md#L312)
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/references/system.md#L14)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/templates/base/quick-reference.md#L67)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/skip-navigation/SKILL.md#L19)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/harden.md#L290) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Skip Links for Keyboard Navigation
  origin: unknown
  backed_by: stated
```

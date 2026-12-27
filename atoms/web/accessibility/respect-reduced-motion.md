---
number: 452
id: web/respect-reduced-motion
title: Respect the reduced-motion setting
kind: rule
summary: When the user's system asks for reduced motion, remove or shorten animations and transitions through a `prefers-reduced-motion` media query.
scope: stack
applies_to: [web]
tags: [accessibility, css]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
enforced_by: []
status: draft
---

## Rule

Any animation or transition you add has a reduced form under `@media (prefers-reduced-motion:
reduce)`: none, or a short fade. Animations driven by a script check the same setting. A global rule
in the base stylesheet can cover the plain cases.

## Why

For people with a vestibular disorder, movement on the screen can cause dizziness or nausea. They
have already said so in their system settings, and the page only has to look.

## Further reading

- [MDN: prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion): the setting, and which movement
  causes trouble.
- [WCAG: Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html): how severe the
  reactions can be.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/accessibility-auditor.md#L53)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/frontend-a11y/SKILL.md#L370)
- [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/animation-vocabulary/SKILL.md#L179)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/design-lint.md#L247)
- [Leonxlnx/taste-skill](../../../research/132901--Leonxlnx--taste-skill--2026-12-23.md)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/templates/base/quick-reference.md#L71)
- [Nutlope/hallmark](../../../research/72350--Nutlope--hallmark--2026-12-23.md)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/animate.md#L81)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/view-transitions/references/rule.md#L173)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: prefers-reduced-motion
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/design-system/accessibility.md
  locator: Motion (2.3.3)
  origin: unknown
  backed_by: stated
```

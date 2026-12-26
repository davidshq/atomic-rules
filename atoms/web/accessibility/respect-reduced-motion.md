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

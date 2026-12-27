---
number: 433
id: web/images-get-a-reserved-slot
title: 'Prevent layout shift: reserve the space for each image'
kind: rule
summary: Give every image that loads later a container with a fixed aspect ratio, or width and height attributes, so that the page does not jump.
scope: stack
applies_to: [web]
tags: [layout, images, cls]
params: {}
requires: []
conflicts: []
related:
  - web/check-rendered-visibility-not-presence
enforced_by: []
status: draft
---

## Rule

Reserve the space before the image arrives: set `aspect-ratio` on its container, and let the image
fill it with `object-fit: contain` or `cover`. If the size is known, `width` and `height` on the
`img` do the same. This matters most for images from outside, whose sizes differ.

## Why

Without a reserved space, the content below moves each time an image loads, and the user clicks the
wrong thing.

## Further reading

- [web.dev: Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls): images without
  dimensions are a common cause of content that jumps.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/web-performance-auditor.md#L62)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/performance-optimizer.md#L65)
- [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/fix-layout-shift/CATALOG.md#L42)
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/references/perf.md#L51)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/templates/base/quick-reference.md#L109)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/optimize.md#L205)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/dimensions/SKILL.md#L36)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TAILWIND_BEST_PRACTICES.md
  locator: Use Fixed Aspect-Ratio Containers and object-fit
  origin: unknown
  backed_by: stated
```

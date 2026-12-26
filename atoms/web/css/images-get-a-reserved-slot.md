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

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TAILWIND_BEST_PRACTICES.md
  locator: Use Fixed Aspect-Ratio Containers and object-fit
  origin: unknown
  backed_by: stated
```

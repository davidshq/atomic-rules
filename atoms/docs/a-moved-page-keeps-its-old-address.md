---
number: 111
id: docs/a-moved-page-keeps-its-old-address
title: A moved page keeps its old address
kind: rule
summary: When moving or renaming a page that has been published, add a redirect or alias from its old address, so that links to it keep working.
scope: universal
applies_to: []
tags: [publishing, links]
params:
  grace_period: how long a page may have been public before a move needs a redirect
requires: []
conflicts: []
related:
  - git/rename-tracked-files-with-git-mv
enforced_by: []
status: draft
---

## Rule

When you move or rename a page that has been public for more than {{grace_period}}, add a redirect
from its old address with the site's own mechanism (an alias in the frontmatter, a redirect rule).
Also update the links to it inside the project.

## Why

Other sites, bookmarks and search engines keep the old address, and nobody sees those links break.

## Variants

The source uses 24 hours, and the alias field of its static site generator.

## Further reading

- [Cool URIs](https://www.w3.org/Provider/Style/URI): why an address should outlive a
  reorganization.
- [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects): search engines read
  a permanent server-side redirect most reliably.

## In other rule sets

- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/perfect-docs/links.md#L23)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/redirect-chains/SKILL.md#L22)

## Sources

```yaml
- repo: davidshq/garden
  commit: 1aa574318178
  path: content/AGENTS.md
  locator: second bullet
  origin: unknown
  backed_by: stated
```

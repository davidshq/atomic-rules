---
number: 451
id: web/relative-urls-for-subpath-mounting
title: Generated URLs keep working when the app lives under a subpath
kind: rule
summary: When the app may be mounted under a path prefix, never generate a URL that leaves the prefix out; use the framework's prefix-aware helpers.
scope: stack
applies_to: [web]
tags: [urls, deployment]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When the app can be deployed under a path prefix (`https://example.org/tool/` rather than at the
domain root), never write or generate a URL such as `/items` that leaves out the prefix. Use the
framework's helpers or base path setting, which include the mount prefix, or URLs the server passes to
the page.

A relative link works too, but it is resolved against the address of the current page, so it breaks on
deeper pages and when the slash after the prefix is missing.

## Why

A root-relative URL works in development, where the app sits at `/`, and breaks only in the deployments
that mount it under a prefix, which are rarely the ones anyone tests.

## Notes

Added in review (2026-12-23), not in the source: where a relative link breaks. Tested: `items/5` on
`/tool` leads to `/items/5`. The rule used to forbid every URL that starts with `/`, which
also covers what the helpers return.

## Further reading

- [MDN: Resolving relative references](https://developer.mozilla.org/en-US/docs/Web/API/URL_API/Resolving_relative_references): how the browser
  combines a relative address with the page's own.
- [Vite: Public Base Path](https://vite.dev/guide/build): one framework's setting for a nested path.

## In other rule sets

- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vitepress/references/recipes-deploy.md#L35) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code Style, third bullet
  origin: unknown
  backed_by: stated
```

---
number: 410
id: web/a-reload-works-on-every-client-side-route
title: A reload works on every client-side route
kind: rule
summary: The host answers unknown page paths of a single-page app with the app's HTML and status 200; missing scripts and API paths still answer 404.
scope: stack
applies_to: [web]
tags: [routing, deployment]
params: {}
requires: []
conflicts: []
related:
  - tooling/health-check-after-a-deploy
  - web/relative-urls-for-subpath-mounting
  - web/cache-hashed-files-for-good-and-the-page-never
  - testing/try-the-production-build-before-deploying
enforced_by: []
status: draft
---

## Rule

Configure the host of a single-page app to answer any page path with the app's `index.html` and
status 200. Use a rewrite, not a redirect, so that the address stays as it was. The app itself shows
a "not found" page for a route it does not know.

Leave out the folder with scripts and styles, and the API: a missing file there must answer 404.

Test it on the deployed site: open a deep link in a new tab, and reload it.

## Why

Clicking through the app never asks the server for these paths, so everything works until somebody
reloads or shares a link. The development server does the rewrite by itself, which hides the gap.

## Notes

Added here, not in the source: the exception for files and the API. A catch-all without it answers a
request for a missing script with HTML, and the browser reports a syntax error instead of a missing
file.

## Further reading

- [Cloudflare: Single Page Application routing](https://developers.cloudflare.com/workers/static-assets/routing/single-page-application/):
  a request that matches no file gets `index.html` with status 200.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/skills/deployment/SKILL.md
  locator: SPA Routing; Page Not Found Errors
  origin: unknown
  backed_by: stated
```

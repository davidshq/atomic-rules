---
number: 415
id: web/cache-hashed-files-for-good-and-the-page-never
title: Cache hashed files for good, and the page never
kind: rule
summary: Files whose names contain a content hash get a one-year immutable cache header; the HTML that names them is revalidated on every request.
scope: stack
applies_to: [web]
tags: [caching, deployment]
params: {}
requires: []
conflicts: []
related:
  - tooling/health-check-after-a-deploy
  - tooling/stamp-each-build
  - web/a-reload-works-on-every-client-side-route
enforced_by: []
status: draft
---

## Rule

- Files with a content hash in the name (`app.3f9c1a.js`): `Cache-Control: public, max-age=31536000,
  immutable`.
- The HTML page, and every other file whose name stays the same while its content changes, such as a
  service worker or a manifest: `Cache-Control: no-cache`, which means "ask before using the copy".

Set the long header only for the folder that holds hashed files. After a deploy, look at the headers
of the live page and of one script.

## Why

The page is what points a browser at the new files. If the page is cached, users stay on the old
release until it expires, and may ask for scripts that the deploy has removed.

## Notes

Added here, not in the source: the files with fixed names other than the page, and the check after a
deploy.

## Further reading

- [MDN: HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching): `no-cache` makes the
  browser ask the server before it uses its copy.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/skills/deployment/SKILL.md
  locator: Caching Strategy
  origin: unknown
  backed_by: stated
```

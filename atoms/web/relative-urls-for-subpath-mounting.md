---
id: web/relative-urls-for-subpath-mounting
title: Generated URLs are relative, so the app can live under a subpath
kind: rule
summary: Never generate a URL that starts with "/" when the app may be mounted under a path prefix; use relative links or the framework's prefix-aware helpers.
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
domain root), never write or generate a URL that starts with `/`. Use relative links, URLs the server
passes to the page, or the framework's helpers that include the mount prefix.

## Why

A root-relative URL works in development, where the app sits at `/`, and breaks only in the deployments
that mount it under a prefix, which are rarely the ones anyone tests.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code Style, third bullet
  origin: unknown
  backed_by: stated
```

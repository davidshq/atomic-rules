---
number: 351
id: testing/try-the-production-build-before-deploying
title: Try the production build before deploying
kind: rule
summary: Before a deploy, build for production, serve that output locally and walk the main paths; the development server does not show build problems.
scope: stack
applies_to: [web]
tags: [build, deployment, smoke-test]
params:
  build_command: the command that makes a production build
  preview_command: the command that serves that build locally
requires: []
conflicts: []
related:
  - tooling/verify-the-bundle-holds-its-settings
  - tooling/health-check-after-a-deploy
  - web/spa-fallback
  - testing/smoke-test-the-app-after-a-dependency-bump
enforced_by: []
status: draft
---

## Rule

Before you deploy, or say that a change to the build, the dependencies or the settings is done, run
`{{build_command}}` and `{{preview_command}}`. In the built app, open the main pages, sign in, load
data, and open a protected page. The browser's console must show no errors.

A passing test suite and a working development server do not replace this.

## Why

The production build is a different program: minified, split into chunks, without development
checks, and with its settings fixed at build time. A missing variable, a removed function or a chunk
that fails to load shows up only there.

## Further reading

- [Vite: deploying a static site](https://vite.dev/guide/static-deploy): `vite preview` serves the built app
  locally; it is not a production server.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/vite-patterns/SKILL.md#L360)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/skills/deployment/SKILL.md
  locator: Local Testing Before Deployment; Deployment Checklist
  origin: unknown
  backed_by: stated
```

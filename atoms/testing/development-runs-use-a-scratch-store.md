---
id: testing/development-runs-use-a-scratch-store
title: Development runs use a scratch store
kind: rule
summary: Give a tool that keeps user data an option for the location of its store, and point every development and test run at a scratch one.
scope: universal
applies_to: []
tags: [development, data-loss]
params: {}
requires: []
conflicts: []
related:
  - testing/concurrent-runs-share-no-writable-state
  - tooling/scratch-files-only-under-the-scratch-folder
enforced_by: []
status: draft
---

## Rule

Every command of a tool that keeps data in a fixed place, such as a folder in the home folder,
accepts an option for another place (`--store <dir>`). Use it for every run of a development build.
Never try a change on your own real data.

## Why

The developer is usually also a user. One run of a half-finished build can damage the only copy of
real data.

## Sources

```yaml
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: docs/DEVELOPMENT.md
  locator: Getting Started, "--store <dir> is the key development flag"; Development Workflow
  origin: unknown
  backed_by: stated
```

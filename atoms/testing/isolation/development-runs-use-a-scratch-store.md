---
number: 279
id: testing/development-runs-use-a-scratch-store
title: Development runs use a scratch store
kind: rule
summary: When a tool keeps user data in a fixed place, give it an option for another place, and point every development and test run at a scratch store.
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

When a tool keeps user data in a fixed place, such as a folder in the home folder, every command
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

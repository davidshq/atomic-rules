---
id: tooling/stamp-each-build
title: Each build carries its commit and build time
kind: rule
summary: Have the build write its version, commit, dirty flag and build time into the output, and show them in the program and its log.
scope: universal
applies_to: []
tags: [builds, diagnosis, packaging]
params: {}
requires: []
conflicts: []
related:
  - workflow/check-which-build-is-running-before-diagnosing
enforced_by: []
status: draft
---

## Rule

The build step writes a small file into its output with the version, the commit, whether the working
tree had uncommitted changes, and the build time. The program logs it at startup and shows it
somewhere the user can find, such as a settings screen or `--version`.

Packaging refuses a tree with uncommitted changes to the build's inputs. An explicit override allows
a deliberate local build, and its stamp says that the tree was dirty.

## Why

Between releases the version number stays the same, so it cannot tell two builds apart. A stamp
answers "is this the build I tested?" without guessing.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: The rules, "Build stamp"
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Verification, last bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-23
```

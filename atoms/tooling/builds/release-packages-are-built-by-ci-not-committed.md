---
number: 384
id: tooling/release-packages-are-built-by-ci-not-committed
title: Release packages are built by CI, not committed
kind: rule
summary: Do not keep built archives in the repo; CI builds them from the tagged commit and attaches them to the release, and one script builds the same locally.
scope: universal
applies_to: []
tags: [release, packaging]
params: {}
requires: []
conflicts: []
related:
  - tooling/stamp-each-build
  - tooling/build-outputs-go-in-one-folder
enforced_by: []
status: draft
---

## Rule

Ignore built packages in git. One script builds them. CI runs it on every push, to show that it
still works, and on a version tag, when it attaches the result to the release. For a local test, run
the same script.

## Why

A committed archive is out of date after the next commit, and nobody can see in a diff what is in
it. It also makes the repo larger for good, with each version.

## Further reading

- [About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases):
  a release packages software with links to its binary files.

## In other rule sets

- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu/references/library-development.md#L161) (part)
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/.pi/skills/release.md#L52) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: DEVELOPER.md
  locator: 8. Git Pre-commit Hook
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/VERSIONING.md
  locator: Best Practices
  origin: unknown
  backed_by: stated
```

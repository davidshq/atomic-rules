---
number: 491
id: workflow/suggest-a-version-bump-but-ask
title: Suggest a version bump, but do not make one unasked
kind: rule
summary: When a change seems to need a new version, say so and suggest patch, minor or major; change the version only after the user says yes.
scope: universal
applies_to: []
tags: [versioning, releases]
params: {}
requires: []
conflicts: []
related:
  - workflow/settle-the-version-before-the-merge
  - docs/changelog-entry-ships-with-the-change
enforced_by: []
status: draft
---

## Rule

When a change seems to call for a new version (a fix or feature that users see, a coming release or
pull request), ask whether to raise it, and suggest patch, minor or major with the reason. Do not
change the version without a yes.

When preparing a commit, also say if the version has not changed since the last released one.

## Why

A version number is a promise to users about what changed, so the choice is the user's. It is also
easily forgotten, so the agent should raise it.

## Further reading

- [Semantic Versioning](https://semver.org/): what patch, minor and major mean.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Verification, last bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-23
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/prep-for-commit.md
  locator: second and third bullets
  origin: user
  backed_by: stated
- repo: davidshq/ruledex-store
  commit: 0b354060d794
  path: osc/hello-ltr/.cursor/commands/prepare-for-commit.md
  locator: bullets on the version
  origin: user
  backed_by: stated
```

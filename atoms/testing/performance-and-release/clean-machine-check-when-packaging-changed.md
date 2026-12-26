---
number: 272
id: testing/clean-machine-check-when-packaging-changed
title: A clean-machine check when packaging changed
kind: rule
summary: Before a release, install and run the candidate on a clean machine, but only when packaging, install or download code changed.
scope: universal
applies_to: []
tags: [release, packaging]
params:
  packaging_paths: the files whose change calls for the check
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Before a release, check whether packaging, installing or downloading changed since the last one:
`git diff --stat <last-tag> HEAD -- {{packaging_paths}}`. If it did, install the release candidate on a
clean machine for each platform, with none of the project's tools present, and use it there the way a new
user would, through its main tasks.

Do all of it yourself, the interactive parts too, by scripted install and the integration tests. Ask the
user only for what no test can show, and say what that is. When a platform's check is skipped, the
release notes say so.

## Why

A developer's machine has everything installed, so it cannot show that an installer forgot a file.
The check is slow, which is why it is tied to the files that can break it.

## Variants

For a compiler with an editor, the source builds, runs and debugs a program on the clean machine, the
editor part included.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .claude/skills/release/SKILL.md
  locator: section 5, item 3
  origin: user
  backed_by: stated
  date: 2026-12-06
```

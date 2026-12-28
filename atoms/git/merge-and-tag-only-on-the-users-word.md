---
number: 148
id: git/merge-and-tag-only-on-the-users-word
title: Merge and tag only on the user's word
kind: rule
summary: Never merge a pull request or push a tag without the user saying yes for that action; tag only after the full checks have passed.
scope: universal
applies_to: []
tags: [release, pull-requests, tags]
params: {}
requires: []
conflicts: []
related:
  - git/commit-only-on-an-explicit-request
  - safety/a-yes-covers-one-action
enforced_by: []
status: draft
---

## Rule

Never merge a pull request into the main branch without the user's word. Ask before pushing a tag, and
push it only on a yes. A tag goes on the merge commit, and only after the full pre-merge checks have
passed on that code.

## Why

Both actions are seen by others and are hard to take back. Where pushing a tag starts the release
workflow, the tag is the publication, and the release workflow may not repeat every check.

## In other rule sets

- [antfu/skills](../../research/6173--antfu--skills--2026-12-23.md): "Never merge; the maintainer does"
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/.agents/skills/release-openspec/SKILL.md#L140): "merge or enqueue only when the user asked to release or continue"
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-fix.md#L289) (part): "so a human remains the gatekeeper before merge."
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/docs/issue-driven-orchestration.md#L118) (part): "There is no auto-merge"

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .claude/skills/release/SKILL.md
  locator: end of section 6; section 7 item 1
  origin: user
  backed_by: stated
  date: 2026-12-06
```

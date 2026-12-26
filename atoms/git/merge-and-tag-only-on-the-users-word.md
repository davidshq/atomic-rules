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

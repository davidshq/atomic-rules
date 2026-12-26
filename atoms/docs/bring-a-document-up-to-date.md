---
number: 114
id: docs/bring-a-document-up-to-date
title: Bring a document up to date with the code
kind: procedure
summary: Given a document, check each claim in it against the code, fix what is wrong or missing, keep the facts that still hold, and report the changes.
scope: universal
applies_to: []
tags: [drift, documentation]
params: {}
requires: []
conflicts: []
related:
  - docs/code-change-updates-its-docs-in-the-same-change
  - docs/describe-the-present-not-the-history
  - docs/restructuring-moves-facts-never-drops-them
  - writing/smallest-diff-no-churn
  - docs/never-hand-edit-generated-files
enforced_by: []
status: draft
---

## Steps

When the user asks to update a document:

1. Read all of it, and check whether it is generated. If it is, change its source instead.
2. List the claims that can be checked: paths, commands, names, settings, defaults, steps, version
   numbers. Check each against the code. Do not trust another document as proof.
3. Look for what is missing: read the code the document describes, and its commits since the
   document last changed.
4. Fix what is wrong and add what is missing. Leave correct text as it is. Do not drop a route, a
   setting or a caveat because it makes the page long; move it if it is in the wrong place.
5. Write what is true now, not what changed. The history goes into the changelog of the package you
   changed.
6. If the code looks wrong and the document right, do not change either: tell the user.
7. Reply with what was wrong, what was added, and what you could not check.

## Why

"Update this doc" invites a rewrite in fresh words, which reads as current and checks nothing. Going
claim by claim finds the two lines that are wrong and leaves the rest alone.

## Notes

The commands in the sources are one sentence; the skills add the changelog and the rule about
keeping facts. Steps 2, 3, 6 and 7 were spelled out here.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/commands/update-doc.md
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/skills/update-doc/SKILL.md
  locator: whole skill
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/commands/update-doc.mdc
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/skills/update-doc/SKILL.md
  locator: whole skill
  origin: unknown
  backed_by: stated
```

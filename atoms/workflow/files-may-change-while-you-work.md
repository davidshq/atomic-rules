---
number: 474
id: workflow/files-may-change-while-you-work
title: Files may change while you work
kind: rule
summary: The user or another session may edit files during your work; keep going, reread before you edit, and mention it only when it affects what you are doing.
scope: universal
applies_to: []
tags: [concurrent-edits, sessions]
params: {}
requires: []
conflicts: []
related:
  - safety/never-discard-changes-you-did-not-make
  - workflow/mark-code-you-are-debugging
enforced_by: []
status: draft
---

## Rule

The user, or another session, may edit files while you work. That is normal, so do not stop for it.
Read a file again before you edit it if it may have changed.

Mention it only when it matters to the work: an edit no longer applies, or a script of yours could
overwrite the other change.

## Why

An agent that treats every outside edit as an incident interrupts the user about the user's own
work. One that does not look before it writes loses that work.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Scope, last bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-23
```

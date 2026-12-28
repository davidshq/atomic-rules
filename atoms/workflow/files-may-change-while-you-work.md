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
Read a file again before you edit it if it may have changed, and keep the other changes. If your edit would
conflict with them, stop and ask.

Mention it only when it matters to the work: an edit no longer applies, or a script of yours could
overwrite the other change.

## Why

An agent that treats every outside edit as an incident interrupts the user about the user's own
work. One that does not look before it writes loses that work.

## Notes

Added in review (2026-12-26), not in the source: keep the other changes, and ask on a conflict.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-doc-review/references/open-questions-defer.md#L75): "Before every append, re-read the document from disk"
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/writing-fragments/SKILL.md#L75): "Before every write: re-read the file from disk."
- [earendil-works/pi](../../research/128952--earendil-works--pi--2026-12-23.md) (part): "Several sessions share one folder: no stash, no reset"
- [steipete/agent-scripts](../../research/7740--steipete--agent-scripts--2026-12-23.md) (part): "Unknown changes belong to another agent"
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/api-version-migration.md#L26) (opposite): an unexpected change means another process is at work: stop and
  investigate.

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

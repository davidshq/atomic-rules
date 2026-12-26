---
number: 112
id: docs/append-only-histories-are-never-rewritten
title: Append-only histories are never rewritten
kind: rule
summary: Name the files that are append-only histories; never delete, truncate or rewrite them, and a cleanup or a stale date is not permission to.
scope: universal
applies_to: []
tags: [documentation, history, cleanup]
params:
  history_files: the append-only history files, such as an audit of what each commit changed, a brainstorm log, a log of full test runs
requires: []
conflicts: []
related:
  - docs/completed-work-moves-to-the-archive
  - docs/describe-the-present-not-the-history
  - testing/record-only-the-coverage-actually-run
enforced_by: []
status: draft
---

## Rule

- These files are living histories: {{history_files}}. Do not delete, truncate, reword or prune them.
- A documentation scrub, a to-do cleanup or an old date is not consent. Mark a done item in place
  instead of removing it, and add new entries the way the file's own instructions say.
- The one exception is data that may not stay, such as a secret or personal data. Tell the user, replace
  only that part, and say in the file that something was removed.

## Why

To an agent tidying up, a history reads as clutter, and it is often a record that nothing else holds.

## Seen in practice

Agents deleted the commit audit during a cleanup of the to-do folder, and later scrubs removed ticked
rows from the brainstorm log.

## Variants

The source's test-run log says when to add to it: after a full run you worked through, not for a single
spec or a hook run.

Another source corrects a wrong entry with a note in a later entry, never in the old one.

## Notes

This marks an exception to the practice of archiving done to-do items
(`docs/completed-work-moves-to-the-archive`):
a file declared a history keeps its ticked rows.

Added in review (2026-12-23), not in the source: the exception for data that may not stay.

## Further reading

- [Architecture decision record](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record):
  Microsoft keeps its decision log append-only: a changed decision gets a new record that replaces the old.
- [Removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository):
  a leaked secret is revoked or rotated first; removing the text alone does not make it safe.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/agentic-os/SKILL.md#L383)
- [github/spec-kit](../../research/156696--github--spec-kit--2026-12-23.md)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/templates/DEBUG.md#L86) (part)
- [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice/blob/dbe0183e0a6aedd34db44ec1bcd9a458644e6b62/.claude/commands/workflows/best-practice/workflow-claude-commands.md#L95) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/living-histories.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-08-13
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: living-histories entry
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-ops
  commit: 7d5c3547dae0
  path: README.md
  locator: Conventions, first bullet
  origin: unknown
  backed_by: stated
```

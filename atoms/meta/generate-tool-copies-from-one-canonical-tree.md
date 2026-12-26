---
number: 165
id: meta/generate-tool-copies-from-one-canonical-tree
title: Generate each tool's copy from one canonical tree
kind: pattern
summary: 'Only when rules need per-tool features an import cannot carry: author in one tool''s folder, generate the other''s, and fail CI on a stale copy.'
scope: universal
applies_to: []
tags: [rules, multi-tool, ci]
params: {}
requires: []
conflicts:
  - meta/one-skills-folder-for-every-tool
  - meta/one-rules-file-imported-per-tool
related:
  - meta/planning-tool-config-carries-artifact-rules
enforced_by: []
status: draft
---

## Rule

Use this only when the rules depend on a tool's own features, such as rules loaded only for certain
paths, that importing one shared file cannot carry. Otherwise import one rules file and symlink one
skills folder.

- Write rules, skills and commands in one tool's folder only. A script generates the other tool's
  folder from it, translating frontmatter and command names.
- Never edit the generated folder by hand; the next run overwrites it. There are no copies that exist
  in the generated tool only.
- The script has a `--check` mode, and CI runs it, so a hand edit or a forgotten sync fails the build.

## Why

Two hand-kept copies of the same conventions drift, and then one repo behaves differently depending on
which tool opened it. One canonical tree means a change lands in both at once.

## Seen in practice

When the source dropped one client, it deleted that client's rules, skills and commands from both trees in
one commit.

## Notes

The costs the source records: an edit to the generated folder is silently discarded and only CI says
so; the sync script must follow two upstream frontmatter formats; and the canonical tool's format
decides what the other can express.

This is the third arrangement in the library, after `meta/one-rules-file-imported-per-tool` and
`meta/one-skills-folder-for-every-tool`. It suits rule sets that use each tool's own features, such as
path scoping, which a plain import cannot carry.

Added in review (2026-12-21), not in the source: the condition for using this instead of an import and a
symlink, and the conflicts with those atoms.

## Further reading

- [Memory](https://code.claude.com/docs/en/memory): path-scoped rules, a feature that an import cannot
  carry.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/skill-anatomy.md#L124)
- [pbakaus/impeccable](../../research/130167--pbakaus--impeccable--2026-12-23.md)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/skill-host-compat/SKILL.md#L33) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: scripts/sync-claude-from-cursor.sh
  locator: header
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0052-agent-rules-as-versioned-code.md
  locator: Decision, first paragraph; Consequences
  origin: unknown
  backed_by: stated
  date: 2026-06-14
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/guidance-in-repo-not-memory.mdc
  locator: second paragraph
  origin: unknown
  backed_by: stated
```

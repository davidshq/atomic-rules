---
id: meta/generate-tool-copies-from-one-canonical-tree
title: Generate each tool's copy from one canonical tree
kind: pattern
summary: Author rules, skills and commands in one tool's folder; a script generates the other tool's folder, and CI fails when the generated copy is stale.
scope: universal
applies_to: []
tags: [rules, multi-tool, ci]
params: {}
requires: []
conflicts: []
related:
  - meta/one-rules-file-imported-per-tool
  - meta/one-skills-folder-for-every-tool
  - meta/planning-tool-config-carries-artifact-rules
enforced_by: []
status: draft
sources:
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
---

## Rule

- Write rules, skills and commands in one tool's folder only. A script generates the other tool's
  folder from it, translating frontmatter and command names.
- Never edit the generated folder by hand; the next run overwrites it. There are no copies that exist
  in the generated tool only.
- The script has a `--check` mode, and CI runs it, so a hand edit or a forgotten sync fails the build.

## Why

Two hand-kept copies of the same conventions drift, and then one repo behaves differently depending on
which tool opened it. One canonical tree means a change lands in both at once: the source removed one
client and deleted its rules, skills and commands from both trees in one commit.

## Notes

The costs the source records: an edit to the generated folder is silently discarded and only CI says
so; the sync script must follow two upstream frontmatter formats; and the canonical tool's format
decides what the other can express.

This is the third arrangement in the library, after importing one tool-neutral file and symlinking one
skills folder. It suits rule sets that use each tool's own features, such as path scoping, which a
plain import cannot carry.

---
id: meta/one-rules-file-imported-per-tool
title: One rules file, imported by each tool's own file
kind: pattern
summary: Keep the project's rules in one tool-neutral file and make each tool's instructions file a short import of it.
scope: universal
applies_to: []
tags: [structure, agents-md, imports]
params: {}
requires: []
conflicts:
  - meta/generate-tool-copies-from-one-canonical-tree
related:
  - meta/topic-files-imported-by-the-root
  - meta/one-skills-folder-for-every-tool
  - meta/human-guides-own-shared-conventions
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: CLAUDE.md
    locator: whole file
    origin: unknown
    backed_by: stated
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: CLAUDE.md
    locator: whole file
    origin: unknown
    backed_by: stated
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: .claude/commands/review-chat.md
    locator: whole file
    origin: unknown
    backed_by: stated
---

## Rule

Keep the project's rules in one tool-neutral file (`AGENTS.md`). A tool that reads a file of its own
gets a file of a few lines that says where the rules are and imports them, for example a `CLAUDE.md`
holding only:

```
The project rules are in `AGENTS.md`, which Claude Code loads by this import:

@AGENTS.md
```

Put no rule in the tool's own file.

## Why

With two files that each hold rules, the copies drift, and an agent follows whichever one its tool
loaded. One file with imports has one place to edit and one place to review.

## Variants

A second source's `CLAUDE.md` holds one line pointing at `AGENTS.md` as canonical, without an
import. Its one slash command is also only a pointer: "Follow the shared code-review instructions in
`AGENTS.md`", so the review rules have one home and every tool reaches them.

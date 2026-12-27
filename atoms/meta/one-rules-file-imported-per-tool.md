---
number: 170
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
---

## Rule

Keep the project's rules in one tool-neutral file (`AGENTS.md`). A tool that reads a file of its own
gets a file of a few lines that says where the rules are and imports them, for example a `CLAUDE.md`
holding only:

```
The project rules are in `AGENTS.md`, which Claude Code loads by this import:

@AGENTS.md
```

Keep that file a pointer. Put something else in it only when it is necessary: an instruction that holds
for that tool alone and has no place in the shared file.

## Why

With two files that each hold rules, the copies drift, and an agent follows whichever one its tool
loaded. One file with imports has one place to edit and one place to review.

## Variants

A second source's `CLAUDE.md` holds one line pointing at `AGENTS.md` as canonical, without an
import. Its one slash command is also only a pointer: "Follow the shared code-review instructions in
`AGENTS.md`", so the review rules have one home and every tool reaches them.

Three related projects keep their rules in one tool's rules folder. Their `CLAUDE.md` says that the
rules bind every assistant, and that a tool which does not load the folder by itself must open and
read each file. Nothing checks that it does; an import does not depend on the agent complying.

## Notes

Changed in review (2026-12-23), on the library owner's decision: keep a `CLAUDE.md`, as a pointer unless
more is necessary. Before, this atom allowed no rule in it at all.

Claude Code 2.1.277 and later reads `AGENTS.md` by itself, but only when the project has no `CLAUDE.md` or
`CLAUDE.local.md`. The pointer also works in older versions, and when someone adds a `CLAUDE.local.md`.

## Further reading

- [AGENTS.md](https://agents.md/): the shared format, a README for agents.
- [Memory](https://code.claude.com/docs/en/memory): when Claude Code reads `AGENTS.md` by itself, and the
  import for sharing one file with other tools, with Claude's own instructions below it.

## In other rule sets

- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/RELEASE-NOTES.md#L344)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/AGENTS.md#L9) (part)
- [steipete/agent-scripts](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/skills/codex-first/SKILL.md#L204) (part)

## Sources

```yaml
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
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: CLAUDE.md
  locator: Mandatory (every environment)
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: CLAUDE.md
  locator: Cursor rules (mandatory in every environment)
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: CLAUDE.md
  locator: Mandatory (every environment)
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/ruledex
  commit: a2caa6ddc7c8
  path: AGENTS.md
  locator: opening
  origin: unknown
  backed_by: stated
```

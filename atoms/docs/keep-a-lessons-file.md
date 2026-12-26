---
number: 123
id: docs/keep-a-lessons-file
title: Keep a lessons file, and read it before working in its area
kind: pattern
summary: Record corrected mistakes and non-obvious pitfalls in one lessons file, as lesson, context, pattern and when it applies; read it before work there.
scope: universal
applies_to: []
tags: [lessons, knowledge, records]
params:
  lessons_file: the path of the lessons file
requires: []
conflicts: []
related:
  - meta/rules-live-in-the-repo-not-agent-memory
  - docs/dev-log-only-what-changes-a-later-decision
  - docs/single-source-of-truth
enforced_by: []
status: draft
---

## Rule

Keep lessons in `{{lessons_file}}`. Add an entry when:

- the user corrects a mistake of yours;
- something does not work for a reason that is not obvious;
- a bug fix showed a constraint that is written down nowhere.

Each entry has a title that starts with its topic, and four parts:

- **Lesson:** one sentence;
- **Context:** what happened, briefly;
- **Pattern:** what to do, and what not to do, with a short example;
- **When to apply:** the code or the situation it covers.

Write the principle and the right pattern, not the story of one fix. What belongs in a specialist
guide (the database, the design system) goes there instead. When the thing an entry describes is
removed, remove the entry or mark it historical.

Before working in an area, search the lessons file for it and read what you find.

## Why

The same pitfall costs the same hour in every session that does not know about it. "When to apply"
is what lets a later reader decide in one line whether an entry concerns them.

## Notes

The two lessons files in the sources grew to about 750 and 1,900 lines, longer than an agent will
read before a task. That is why this atom says to search for the area; the sources say to read the
file. A lesson that must hold every time belongs in the rules, or in a check.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.kiro/steering/lessons-learned.md#L1)
- [EveryInc/compound-engineering-plugin](../../research/26547--EveryInc--compound-engineering-plugin--2026-12-23.md)
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/model-migration.md#L1524) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/chat-lessons-standards.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: How to Use, and the form of the entries
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: form of the entries
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/skills/chat-lessons/SKILL.md
  locator: whole skill
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/lessons-learned.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: .cursorrules
  locator: fourth and fifth bullets
  origin: unknown
  backed_by: stated
- repo: davidshq/iforgot2
  commit: 5772a58fa856
  path: .cursor/rules/keep-changelog.mdc
  locator: COMMON-PROBLEMS.md
  origin: user
  backed_by: stated
- repo: davidshq/ruledex-store
  commit: 0b354060d794
  path: osc/hello-ltr/.cursor/commands/review-code-changes.md
  locator: '"Did you learn any important lessons"'
  origin: user
  backed_by: stated
```

---
number: 171
id: meta/one-skills-folder-for-every-tool
title: One skills folder, shared by every tool
kind: pattern
summary: Keep project skills in one tool-neutral folder in the portable skill format, and point each tool's own skills path at it with a symlink.
scope: universal
applies_to: []
tags: [skills, structure, multi-tool]
params:
  skills_dir: the shared skills folder
requires: []
conflicts:
  - meta/generate-tool-copies-from-one-canonical-tree
related:
  - meta/one-rules-file-imported-per-tool
  - meta/place-each-convention-by-when-it-must-fire
enforced_by: []
status: draft
---

## Rule

Keep the project's skills in `{{skills_dir}}`, one folder per skill holding a `SKILL.md` with YAML
frontmatter. That folder is the source of truth. A tool that looks for skills elsewhere gets a
symlink to it (for example `.claude/skills -> ../{{skills_dir}}`), never a copy.

When adding or changing a skill, edit it in the shared folder, and keep its instructions free of any
one tool's names unless a tool-specific step is essential.

## Why

Several agent tools read the same skill format from different paths. Copies per tool drift; a symlink
gives every tool the same text, and a team whose members use different tools keeps one set of skills.

## Variants

The source uses `.agents/skills/`, read by Codex, Cursor and Gemini, with `.claude/skills` as the
symlink. Tools that copy the project tree may trip on the symlink: the source's mutation-testing
config excludes both folders for that reason.

## Notes

Added in review (2026-12-22), not in the source: Git for Windows checks a symlink out as a small text file
unless `core.symlinks` is on and the user may create symlinks (Developer Mode, or Git run as an
administrator). The tool then finds no skills and reports no error. A project with contributors on Windows
should document the setting, and how to repair a clone made without it.

## Further reading

- [Agent Skills specification](https://agentskills.io/specification): the portable format.
- [Codex skills](https://developers.openai.com/codex/skills) and
  [Cursor skills](https://cursor.com/docs/skills): both read `.agents/skills`.
- [Skills](https://code.claude.com/docs/en/skills): a skill folder in Claude Code may be a symlink.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/AGENTS.md#L110)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Shared agent skills
  origin: unknown
  backed_by: stated
```

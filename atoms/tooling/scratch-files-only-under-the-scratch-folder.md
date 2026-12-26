---
number: 389
id: tooling/scratch-files-only-under-the-scratch-folder
title: Scratch files go only under the scratch folder
kind: guard
summary: A pre-tool hook that refuses a file written into the build folder unless it is under the scratch folder or another allowed folder.
scope: repo
applies_to: [claude-code]
tags: [hooks, scratch, build-folder]
params:
  build_dir: the build output folder
  allowed: the subfolders the agent may write to
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Check

A `PreToolUse` hook refuses (exit 2):

- on `Write|Edit`: a file under `{{build_dir}}` that is at its top level or outside {{allowed}};
- on the shell tools: a redirect (`>` or `>>`) into a file at the top level of `{{build_dir}}`.

The message says where scratch output goes: "under `{{build_dir}}/scratch/<date>/` (create it first)".

## Why

Scratch files written anywhere in a build folder are mistaken for build outputs, are swept up by tools
that read the folder, and cannot be cleaned by rule. One dated scratch folder can be emptied safely.

## Notes

A `tee` into the build folder is not caught. The source uses `target/`, with `target/scratch/` and
`target/check/` allowed.

Changed in review (2026-12-24): the scope is now `repo`, because keeping scratch files
inside the build folder is a decision of the source repo.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/hooks/guard_tool.py
  locator: TARGET_ROOT_WRITE, TARGET_ALLOWED, check_path
  origin: unknown
  backed_by: stated
```

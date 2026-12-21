---
id: safety/refuse-writes-to-read-only-paths
title: Refuse writes into a read-only folder
kind: guard
summary: A pre-tool hook on Write and Edit that refuses any file whose resolved path lies under a folder declared read-only.
scope: stack
applies_to:
- claude-code
tags:
- hooks
- reference
requires: []
conflicts: []
related:
- safety/reference-clones-are-read-only
enforced_by: []
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/hooks/guard_tool.py
  locator: check_path, the reference clone branch
  origin: unknown
  backed_by: stated
---

## Check

A `PreToolUse` hook on `Write|Edit` resolves `tool_input.file_path` (relative paths against the
project root, symlinks followed). If a declared read-only folder is among its parents, the hook exits
2 with: "`<folder>` is the read-only reference clone."

## Why

The folder sits beside the project, and a relative path or a search result can lead an edit into it
without the agent noticing.

## Notes

Only the Write and Edit tools are checked. A shell command that writes there is not caught.

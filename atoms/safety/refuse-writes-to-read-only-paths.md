---
number: 243
id: safety/refuse-writes-to-read-only-paths
title: Refuse writes into a read-only folder
kind: guard
summary: A pre-tool hook on Write and Edit that refuses any file whose resolved path lies under a folder declared read-only.
scope: stack
applies_to: [claude-code]
tags: [hooks, reference]
params: {}
requires: []
conflicts: []
related:
  - safety/reference-clones-are-read-only
  - git/hook-refuses-writes-in-a-marked-clone
enforced_by: []
status: draft
---

## Check

A `PreToolUse` hook on `Write|Edit` resolves `tool_input.file_path` (relative paths against the
project root, symlinks followed). If a declared read-only folder is among its parents, the hook exits
2 with: "`<folder>` is the read-only reference clone."

Without a hook, the agent tool's permission settings can deny edits under the path, and `sed -i` on it.
Shell redirects and `tee` are matched by command, not by path, so they slip through, unless the tool runs
shell commands in a sandbox that denies writes to the folder. Without one, write that gap down, and keep
a git hook as the backstop.

## Why

The folder sits beside the project, and a relative path or a search result can lead an edit into it
without the agent noticing.

## Notes

Only the Write and Edit tools are checked. A shell command that writes there is not caught.

Added in review (2026-12-23), not in the source: the sandbox. It follows Claude Code's documentation and
was not tested.

## Further reading

- [Claude Code, settings reference](https://code.claude.com/docs/en/settings-reference):
  `sandbox.filesystem.denyWrite`, to which `Edit` deny rules are added.
- [Claude Code, hooks](https://code.claude.com/docs/en/hooks): what exit code 2 does for each event.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/freeze/SKILL.md#L62) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/hooks/guard_tool.py
  locator: check_path, the reference clone branch
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: agent-vm/host-claude-settings.json
  locator: whole file
  origin: unknown
  backed_by: stated
```

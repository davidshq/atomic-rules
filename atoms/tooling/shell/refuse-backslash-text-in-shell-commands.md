---
number: 383
id: tooling/refuse-backslash-text-in-shell-commands
title: Refuse shell commands that pass backslash text to a writer
kind: guard
summary: A pre-tool hook on Bash that refuses a backslash in a heredoc body or in a command that runs an inline script or writes with sed or awk.
scope: stack
applies_to: [claude-code, bash]
tags: [hooks, escaping]
params: {}
requires: []
conflicts: []
related:
  - tooling/no-backslash-text-through-the-shell
enforced_by: []
status: draft
---

## Check

A `PreToolUse` hook on `Bash` refuses (exit 2) a command when either holds:

- the body of a heredoc contains a backslash;
- after the command is split at `|`, `;`, `&` and line ends outside quotes, one piece contains a
  backslash and also runs an inline script or makes text (`python -c`, `perl -e`, `ruby -e`,
  `node -e`, `printf`, `echo -e`), or is a `sed` or `awk` that writes (`-i`, `--in-place`, or a
  redirect into a file).

A `sed` or `awk` that only reads passes. The message: "Text with a backslash goes through the Write or
Edit tool or a script file. Write the script or text to a file under a scratch folder, then run that
file."

## Why

A written rule holds only when the agent recalls it, and the damage is invisible when it happens. A
refusal at the tool call stops the command before it writes.

## Seen in practice

The written rule alone was not enough to stop corrupted files.

## Notes

Known limits: each piece of a pipeline is judged alone, so `grep "a\|b" ... | sed -n 1,40p` passes, as it
should. A backslash that reaches an interpreter by another route (an `echo` piped into `python -`) is
not caught, nor is a `sed` script that writes with its own `w` command.

Added in review (2026-12-22), not in the source: the general reason in the Why.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-debug-session-manager.md#L20) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/hooks/guard_tool.py
  locator: HEREDOC, INLINE_TEXT, EDITOR, WRITES, segments, check_backslashes
  origin: unknown
  backed_by: stated
  date: 2026-11-09
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/hooks/README.md
  locator: '"Known limits"'
  origin: unknown
  backed_by: stated
```

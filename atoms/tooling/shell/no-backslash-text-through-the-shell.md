---
number: 371
id: tooling/no-backslash-text-through-the-shell
title: Text with backslashes does not go through the shell
kind: rule
summary: Write text that contains a backslash with the file tools or a script file, never in a heredoc, an inline script, sed or printf in the shell tool.
scope: stack
applies_to: [claude-code, bash]
tags: [escaping, windows-paths]
params: {}
requires: []
conflicts: []
related: []
enforced_by:
  - tooling/refuse-backslash-text-in-shell-commands
  - tooling/scan-for-stray-control-bytes
status: draft
---

## Rule

Text that contains a backslash goes through the Write or Edit tool, or into a script file that is then
run. That covers Windows paths, C or Python escapes (`\\`, `\n`) and regular expressions. Do not pass
it in a heredoc, an inline `python -c` or `python - <<EOF`, `sed`, `awk` or `printf` in the shell tool.

If a shell edit with backslashes happened anyway, scan the touched files for control bytes (0x00 to
0x1F other than tab and line ends) before moving on.

## Why

Bash collapses `\\` to `\` in an unquoted heredoc and inside double quotes, and quoting is easy to get
wrong across nested layers. Python then reads `\1`, `\v` or `\r` in what is left as control characters,
and writes them into the file. The damage is invisible in most editors and shows up later as a file
that will not parse.

## Notes

A quoted heredoc (`<<'EOF'`) passes backslashes through unchanged; this was tested in review on
2026-12-22. The rule stays strict because one missing quote is enough to do the damage.

Corrected in review (2026-12-22): the source blamed the shell tool for the collapse; it is bash's own
quoting.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/benchmark-models/SKILL.md#L103) (part)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/critique.md#L181) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 5
  origin: unknown
  backed_by: stated
```

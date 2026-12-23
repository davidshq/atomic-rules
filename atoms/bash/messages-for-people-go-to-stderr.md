---
id: bash/messages-for-people-go-to-stderr
title: Prompts and messages go to standard error
kind: rule
summary: Standard output carries only a function's or script's result; prompts, progress and errors go to standard error with `>&2`.
scope: stack
applies_to: [bash]
tags: [output, functions]
params: {}
requires: []
conflicts: []
related:
  - code/no-success-message-after-a-failure
enforced_by: []
status: draft
---

## Rule

Print to standard output only what a caller is meant to capture. Send errors, warnings, progress and
the text before a `read` to standard error, with `>&2`. A function whose result is read with
`$(...)` prints nothing else to standard output.

## Why

A message on standard output ends up inside the captured value, where it is used as a path or a
number. A prompt that is captured is never seen, and the script seems to hang.

## Further reading

- [Google Shell Style Guide, STDOUT vs STDERR](https://google.github.io/styleguide/shellguide.html#s3.1-stdout-vs-stderr): all error messages go to
  standard error.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Interactive User Input; Pattern: Command-Line Argument Parsing'
  origin: unknown
  backed_by: stated
```

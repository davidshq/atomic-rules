---
id: bash/quote-expansions-and-build-lists-in-arrays
title: Quote every expansion and build lists in arrays
kind: rule
summary: Quote every variable and command substitution; keep lists and command lines in arrays, expanded as `"${args[@]}"`, never in a string.
scope: stack
applies_to: [bash]
tags: [quoting, arrays]
params: {}
requires: []
conflicts: []
related:
  - bash/validate-a-number-before-arithmetic
  - code/pass-arguments-as-a-list-not-a-shell-string
enforced_by: []
status: draft
---

## Rule

- Quote every expansion: `"$file"`, `"$(command)"`, `"${list[@]}"`. Leave one unquoted only where
  splitting is wanted, with a comment that says so.
- Keep a list in an array, not in a string with spaces.
- Build a command with optional arguments as an array, then run it:

```bash
args=(--quiet)
[[ -n "$host" ]] && args+=(--host "$host")
tool "${args[@]}"
```

- Do not use `eval` on anything that holds input.

## Why

An unquoted value is split at spaces and expanded as a file pattern. The script then works until a
name holds a space or a `*`, and acts on the wrong files.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Always Quote Variables; Regular Arrays; Common Array Mistakes
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Always Quote Variable Expansions'
  origin: unknown
  backed_by: stated
```

---
number: 18
id: bash/validate-a-number-before-arithmetic
title: Check that a value is a number before doing arithmetic with it
kind: rule
summary: Match a value from outside against `^[0-9]+$` before it reaches `$(( ))`, `(( ))` or `[[ -gt ]]`, which can run code hidden in it.
scope: stack
applies_to: [bash]
tags: [validation, security]
params: {}
requires: []
conflicts: []
related:
  - code/validate-at-the-boundary
  - typescript/parse-numbers-strictly
enforced_by: []
status: draft
---

## Rule

Before a value from a file, an argument or another command is used in `$(( ))`, `(( ))` or a numeric
test such as `[[ "$n" -gt 5 ]]`, check that it is a number:

```bash
[[ "$n" =~ ^[0-9]+$ ]] || { echo "not a number: '$n'" >&2; return 1; }
```

Write `10#$n` when the value may have leading zeros.

## Why

Bash evaluates the text as an expression. A word is read as the name of a variable, `08` is an
invalid octal number, and a value such as `a[$(command)]` runs the command.

## Notes

The source also advises `(( value > limit ))` as the safe way to compare a value that may not be a
number. That is wrong: in Bash 5.3 both `(( ))` and `[[ -gt ]]` ran a command hidden in the value.
The advice on leading zeros was added in extraction.

## Further reading

- [NCC Group, shell arithmetic expansion and evaluation
  abuse](https://www.nccgroup.com/research/shell-arithmetic-expansion-and-evaluation-abuse/): how an
  array index in an arithmetic value runs a command, and why quoting does not help.
- [BashPitfalls, number 46](https://mywiki.wooledge.org/BashPitfalls): validate input before using it in arithmetic.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Validate Numeric Input
  origin: unknown
  backed_by: stated
```

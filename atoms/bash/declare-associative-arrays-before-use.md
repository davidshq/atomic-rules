---
number: 2
id: bash/declare-associative-arrays-before-use
title: Declare an associative array before anything uses it
kind: rule
summary: Run `declare -A` (with `-g` inside a function) before the first use of an associative array; without it, all text keys fall into element 0.
scope: stack
applies_to: [bash]
tags: [arrays, libraries]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Write `declare -A map` before the first use, and before sourcing a file that fills it. Inside a
function, write `declare -gA map` if the array must exist after the function returns. Do not declare
it again in another function: that makes a new local array which hides the first.

## Why

Without the declaration Bash makes an ordinary array. It evaluates each text key as a number, which
gives 0, so every entry overwrites the one before. Under `set -u` it stops with an unbound variable
instead.

## Further reading

- [bash(1), Arrays](https://www.man7.org/linux/man-pages/man1/bash.1.html): associative arrays are created with `declare -A name`.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Pre-Declaring Associative Arrays for Sourced Files
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 33
  origin: unknown
  backed_by: incident
```

---
id: bash/match-literal-text-as-literal-text
title: Match literal text as literal text
kind: rule
summary: 'Use `grep -F --` for a value that is not a pattern, and compare whole fields when only an exact match counts: a plain grep reads dots as wildcards.'
scope: stack
applies_to: [bash]
tags: [grep, input]
params: {}
requires: []
conflicts: []
related:
  - code/check-fuzzy-search-results-for-an-exact-match
  - bash/quote-expansions-and-build-lists-in-arrays
enforced_by: []
status: draft
---

## Rule

To look for a value from a variable, such as an address, a path or a name, write `grep -F --
"$value"`. `-F` turns off patterns, and `--` keeps a value that starts with a dash from being read
as an option.

`-F` still finds the value inside a longer one. When only the exact value counts, compare the field:
`awk -v v="$value" '$1 == v'`, or `grep -Fx` for a whole line.

## Why

In a pattern, a dot matches any character, so a value can match a line it should not, and a value
from outside can hold a pattern of its own.

## Notes

Tested in extraction: a search for `10.0.0.1` also finds `10x0y0z1` without `-F`, and still finds
`10.0.0.10` with it. The source stops at `-F`. Note that `awk -v` interprets backslashes in the
value.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0011-security-measures-ip-validation-fixed-string-matching.md
  locator: Context; Decision
  origin: unknown
  backed_by: stated
```

---
number: 9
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

`-F` still finds the value inside a longer one. When only the exact value counts, compare the field as
text: `awk -v v="$value" '$1"" == v""'`, or `grep -Fx` for a whole line. Without the `""`, awk compares
two values that look like numbers as numbers, so `10` also matches `10.0`.

## Why

In a pattern, a dot matches any character, so a value can match a line it should not, and a value
from outside can hold a pattern of its own.

## Notes

Tested in extraction: a search for `10.0.0.1` also finds `10x0y0z1` without `-F`, and still finds
`10.0.0.10` with it. The source stops at `-F`. Note that `awk -v` interprets backslashes in the
value.

Corrected in review (2026-12-23): the awk command was `$1 == v`. A search for `10` with it also found
`1e1`, `10.0` and `010`.

## Further reading

- [POSIX, awk](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/awk.html): when a value
  counts as a numeric string, and that adding `""` forces a text comparison.
- [grep(1)](https://www.man7.org/linux/man-pages/man1/grep.1.html): `-F` reads the patterns as fixed strings.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0011-security-measures-ip-validation-fixed-string-matching.md
  locator: Context; Decision
  origin: unknown
  backed_by: stated
```

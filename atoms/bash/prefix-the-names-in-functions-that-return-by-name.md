---
id: bash/prefix-the-names-in-functions-that-return-by-name
title: Prefix the names in a function that returns by variable name
kind: rule
summary: In a function that writes to a variable named by its caller, with `local -n` or `printf -v`, give every local name a prefix no caller would use.
scope: stack
applies_to: [bash]
tags: [functions, variables]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

A function that stores its result in a variable its caller names, through `local -n out=$1` or
`printf -v "$1"`, prefixes all its own names, the reference included: `local -n _pf_out=$1; local
_pf_tmp`. `local -n` needs Bash 4.3.

## Why

If the caller's variable has the same name as a local one, the function writes to its own copy. The
caller keeps the old value, and there is no error. If it has the name of the reference itself, Bash
only warns about a circular reference.

## Further reading

- [Greg's Wiki, BashProgramming](https://mywiki.wooledge.org/BashProgramming): shows a name reference that clashes with a
  function's own local variables.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Passing Arrays by Reference (Namerefs); Returning Values via `printf -v` (Variable Name Parameters)
  origin: unknown
  backed_by: stated
```

---
id: bash/a-script-is-functions-and-one-call-to-main
title: A script is functions and one call to main
kind: rule
summary: Put a script's work in functions and end it with `main "$@"`; move shared code to a library file rather than making a script that can also be sourced.
scope: stack
applies_to: [bash]
tags: [structure, libraries]
params: {}
requires: []
conflicts: []
related:
  - bash/strict-mode-in-scripts-explicit-checks-in-libraries
enforced_by: []
status: draft
---

## Rule

- A script that is run holds settings, functions and, as its last line, `main "$@"`. A short
  script that needs no function of its own may stay a plain list of commands.
- A library file only defines functions. It does nothing when it is sourced.
- Code that a second script or a test needs moves to a library file.
- Use the guard `if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then main "$@"; fi` only for a script that
  something really sources, not on every script.

## Why

With work at the top level, sourcing the file to test one function runs all of it. One call at the
end also means that Bash has read the whole file before it starts.

## Notes

Added in review (2026-12-23), not in the source: the exception for a short script.

## Further reading

- [Google Shell Style Guide, main](https://google.github.io/styleguide/shellguide.html#s7.7-main): requires `main` in a script long enough to contain
  at least one other function.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Entry Script Structure (`main()` and `BASH_SOURCE` Guard)'
  origin: unknown
  backed_by: stated
```

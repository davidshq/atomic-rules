---
number: 7
id: bash/know-where-set-e-does-not-stop
title: Know where set -e does not stop
kind: rule
summary: '`set -e` is off inside anything used as a condition and inside `$(...)`; check failures there yourself, and catch an expected failure with `|| rc=$?`.'
scope: stack
applies_to: [bash]
tags: [errors]
params: {}
requires: []
conflicts: []
related:
  - bash/strict-mode-in-scripts-explicit-checks-in-libraries
  - bash/declare-local-apart-from-the-command
  - bash/no-bare-tests-or-increments-under-set-e
enforced_by: []
status: draft
---

## Rule

`set -e` does not stop the script in these places, so check for failure there yourself:

- inside a function that is called as a condition: `if f`, `f && g`, `f || g`, `! f`. The whole body
  of `f` runs on after a failure;
- inside a command substitution, `x=$(first; second)`, where a failure of `first` is lost. `shopt -s
  inherit_errexit` (Bash 4.4) turns the check on there;
- in every command of a pipeline but the last, unless `pipefail` is set.

When a command may fail as part of normal work, say so and keep its status:

```bash
rc=0
some_command || rc=$?
```

## Why

People read `set -e` as "the script stops at the first error". It has exceptions, and they are the
places where a script checks something important, so the failure passes without a sign.

## Notes

Each case was run in Bash 5.3 before this was written. `inherit_errexit` was added in extraction.

## Further reading

- [BashFAQ/105](https://mywiki.wooledge.org/BashFAQ/105): the exceptions of `set -e`, with an example of each.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Common Strict Mode Pitfalls; Capture Exit Codes to Survive `set -e`
  origin: unknown
  backed_by: stated
```

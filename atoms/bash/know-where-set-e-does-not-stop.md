---
number: 7
id: bash/know-where-set-e-does-not-stop
title: Know what set -e misses and what it stops by mistake
kind: rule
summary: '`set -e` misses failures in conditions and in `$(...)`, and stops on harmless ones such as `((n++))` at 0; check the first yourself, and avoid the second.'
scope: stack
applies_to: [bash]
tags: [errors, conditions]
params: {}
requires: []
conflicts: []
related:
  - bash/strict-mode-in-scripts-explicit-checks-in-libraries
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

`set -e` also stops the script where nothing failed, so do not leave a command that returns nonzero
without meaning a failure:

- Write `if [[ -n "$x" ]]; then command; fi`, not `[[ -n "$x" ]] && command`. As the last line of a
  function or a sourced file, the short form returns 1 when the condition is false, and the caller
  stops.
- Write `n=$((n + 1))`, not `((n++))`. An arithmetic command returns 1 when its result is 0, so
  counting up from 0 ends the script.

## Why

People read `set -e` as "the script stops at the first error". It has exceptions, and they are the
places where a script checks something important, so the failure passes without a sign.
The short test and `((n++))` work in most places and in most tests. They end the script only when the
condition is false or the counter is zero, with no message that says why.

## Seen in practice

Library files that ended in a short test, such as setting colors only if they were not set yet,
stopped the scripts that sourced them.

## Notes

Each case was run in Bash 5.3 before this was written. `inherit_errexit` was added in extraction.

Merged in review (2026-12-26): `bash/no-bare-tests-or-increments-under-set-e` was folded into this atom.

## Further reading

- [BashFAQ/105](https://mywiki.wooledge.org/BashFAQ/105): the exceptions of `set -e`, with an example of each.
- [Google Shell Style Guide, arithmetic](https://google.github.io/styleguide/shellguide.html#s6.9-arithmetic): warns that `(( i++ ))` ends the shell
  under `set -e` when `i` is 0.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Common Strict Mode Pitfalls; Capture Exit Codes to Survive `set -e`
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 49
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Post-Increment with `set -e` Pitfall; `set -e` + `[[ condition ]] && command` in sourced libraries
  origin: unknown
  backed_by: stated
```

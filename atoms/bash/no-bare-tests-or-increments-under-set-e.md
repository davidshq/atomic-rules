---
number: 11
id: bash/no-bare-tests-or-increments-under-set-e
title: No bare tests or increments under set -e
kind: rule
summary: Under `set -e`, use `if` rather than `[[ ... ]] && command` as a function's last line, and `n=$((n + 1))` rather than `((n++))`.
scope: stack
applies_to: [bash]
tags: [errors, conditions]
params: {}
requires: []
conflicts: []
related:
  - bash/know-where-set-e-does-not-stop
enforced_by: []
status: draft
---

## Rule

Under `set -e`, do not leave a command that returns nonzero without meaning a failure:

- Write `if [[ -n "$x" ]]; then command; fi`, not `[[ -n "$x" ]] && command`. As the last line of a
  function or a sourced file, the short form returns 1 when the condition is false, and the caller
  stops.
- Write `n=$((n + 1))`, not `((n++))`. An arithmetic command returns 1 when its result is 0, so
  counting up from 0 ends the script.

## Why

Both forms work in most places and in most tests. They end the script only when the condition is
false or the counter is zero, with no message that says why.

## Seen in practice

Library files that ended in a short test, such as setting colors only if they were not set yet,
stopped the scripts that sourced them.

## Further reading

- [Google Shell Style Guide, arithmetic](https://google.github.io/styleguide/shellguide.html#s6.9-arithmetic): warns that `(( i++ ))` ends the shell
  under `set -e` when `i` is 0.

## Sources

```yaml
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

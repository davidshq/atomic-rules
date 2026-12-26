---
number: 4
id: bash/exit-traps-finish-and-keep-the-exit-code
title: An exit trap finishes its clean-up and keeps the exit code
kind: rule
summary: Save `$?` first in an EXIT trap, turn `set -e` off, tolerate unset variables, and leave with the saved status.
scope: stack
applies_to: [bash]
tags: [cleanup, traps]
params: {}
requires: []
conflicts: []
related:
  - bash/temporary-files-come-from-mktemp
  - bash/know-where-set-e-does-not-stop
enforced_by: []
status: draft
---

## Rule

Write the function behind `trap cleanup EXIT` like this:

```bash
cleanup() {
    local rc=$?
    trap - EXIT
    set +e
    [[ -n "${tmp_dir:-}" ]] && rm -rf "$tmp_dir"
    exit "$rc"
}
trap cleanup EXIT
```

- Save the exit status in the first line, and leave with it.
- Turn `set -e` off, or the first clean-up step that fails skips the others.
- Give every variable a default, `${tmp_dir:-}`. The trap may run before the variable is set, or
  after the function whose local variable it was has returned.
- A second `trap ... EXIT` replaces the first. Where one may exist, read it with `trap -p EXIT` and
  run both.
- If the clean-up sends signals to its own process group, clear the script's own signal traps first,
  or it reports an interruption that never happened.

## Why

The trap runs on every way out of the script, failures included. If it ends with a status of its
own, a failed run is reported as a success or a good one as a failure. If it stops halfway, it
leaves the files and connections it was there to remove.

## Seen in practice

One project hit each of these: a lost exit code, clean-up stopped by an unset variable, a test
helper whose second trap dropped the first, and "interrupted" messages caused by the script's own
`kill`.

## Further reading

- [Greg's Wiki, SignalTrap](https://mywiki.wooledge.org/SignalTrap): when an `EXIT` trap runs, and why it is the preferred place
  for clean-up. It does not cover keeping the exit status.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lessons 20, 21 and 21a; Summary, item 38
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Cleanup Functions and EXIT Traps; EXIT Traps Must Disable `set -e`
  origin: unknown
  backed_by: stated
```

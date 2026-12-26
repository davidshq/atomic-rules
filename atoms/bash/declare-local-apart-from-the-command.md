---
number: 3
id: bash/declare-local-apart-from-the-command
title: Declare a local variable apart from the command that fills it
kind: rule
summary: Write `local x` and `x=$(command)` as two lines; `local x=$(command)` always succeeds and hides the command's failure.
scope: stack
applies_to: [bash]
tags: [errors, variables]
params: {}
requires: []
conflicts: []
related:
  - bash/know-where-set-e-does-not-stop
enforced_by: []
status: draft
---

## Rule

Declare first, assign on the next line:

```bash
local out
out=$(some_command)
```

Never write `local out=$(some_command)`. The same holds for `declare`, `readonly` and `export`.

## Why

The status of the combined line is the status of `local`, which is zero. The failure is lost, `set
-e` does not stop, and `$?` on the next line says that all is well.

## Notes

ShellCheck reports this as SC2155.

## Further reading

- [ShellCheck SC2155](https://www.shellcheck.net/wiki/SC2155): declare and assign separately, or the
  command's return value is ignored.
- [Google Shell Style Guide, local variables](https://google.github.io/styleguide/shellguide.html#s7.5-use-local-variables): declaration and assignment
  must be separate statements when a command substitution gives the value.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Common Strict Mode Pitfalls, pitfall 2
  origin: unknown
  backed_by: stated
```

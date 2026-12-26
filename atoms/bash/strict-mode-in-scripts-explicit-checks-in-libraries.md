---
number: 16
id: bash/strict-mode-in-scripts-explicit-checks-in-libraries
title: Strict mode in scripts, explicit checks in libraries
kind: rule
summary: Start every main script with `set -euo pipefail`; a sourced library does not set it, and handles each failure itself with a return code.
scope: stack
applies_to: [bash]
tags: [errors, libraries]
params: {}
requires: []
conflicts: []
related:
  - bash/know-where-set-e-does-not-stop
  - bash/lint-with-shellcheck-and-format-with-shfmt
enforced_by: []
status: draft
---

## Rule

Start every script that is run, not sourced, with `set -euo pipefail` right after the header.

A file that other scripts source does not change these settings, because they would change for the
caller too. Its functions check each command that can fail, and return a nonzero status with a
message.

Do not count on strict mode as the only error handling. Check the commands that matter yourself.

## Why

Without strict mode a script carries on after a failed command or a misspelled variable name, and
does the next step on wrong data. A library that sets it can end a caller that was handling its own
errors.

## Notes

This is contested. Greg's Wiki advises against turning `pipefail` on for a whole script, and its
authors disagree about `set -e`, because both have exceptions that are easy to miss. The rule holds
only together with explicit checks.

Added in review (2026-12-23), not in the source: the note on the dispute.

## Further reading

- [BashFAQ/105](https://mywiki.wooledge.org/BashFAQ/105): why `set -e` does not do what people expect,
  with views for and against using it.
- [BashPitfalls, number 60](https://mywiki.wooledge.org/BashPitfalls): argues against
  `set -euo pipefail` as a default.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/opensource-packager.md#L155) (part), in rules for a generated `setup.sh`: "Use `set -euo pipefail` for safety"

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Enable Strict Mode; Error Handling in Library Modules
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Use Strict Mode in Main Scripts'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: DEVELOPER.md
  locator: Error Handling
  origin: unknown
  backed_by: stated
```

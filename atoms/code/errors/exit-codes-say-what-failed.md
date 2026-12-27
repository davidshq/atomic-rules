---
number: 42
id: code/exit-codes-say-what-failed
title: Exit codes say what failed
kind: rule
summary: Give each kind of failure a command line tool can have its own exit code, name the codes in one place, and list them in the help text.
scope: universal
applies_to: []
tags: [cli, errors]
params: {}
requires: []
conflicts: []
related:
  - code/no-success-message-after-a-failure
  - code/single-source-for-shared-values
enforced_by: []
status: draft
---

## Rule

A program that scripts or schedulers call returns 0 only on success, and different codes for
failures that the caller would treat differently: bad settings, a missing command, no permission, a
failed check. Define them as named constants in one file. Never write the bare number at the place
of the exit, and never give an existing code a new meaning.

## Why

A caller cannot read a message, but it can read a code. If every failure is 1, it cannot tell "try
again later" from "fix the settings".

## Variants

The source uses 1 for a general error, then 2 for settings, 3 for validation, 4 for permissions, 5
for a missing command and 6 for a state file.

## Notes

The help text and the rule about keeping a code's meaning were added in extraction. Shells use 124
(`timeout`), 126, 127 and codes above 128 themselves, so stay below those.

## Further reading

- [Command line interface guidelines](https://clig.dev/): zero on success, and codes mapped to the most
  important ways to fail.

## In other rule sets

- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/openspec/specs/cli-init/spec.md#L103)
- [steipete/agent-scripts](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/skills/create-cli/references/cli-guidelines.md#L107)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/flaky.md#L229) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: DEVELOPER.md
  locator: Error Code Constants
  origin: unknown
  backed_by: stated
```

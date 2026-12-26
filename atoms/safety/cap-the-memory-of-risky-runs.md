---
number: 225
id: safety/cap-the-memory-of-risky-runs
title: Cap the memory of a run that can exhaust the machine
kind: rule
summary: Start a tool known to use memory without bound under a hard limit, such as ulimit -v, so that it stops by itself instead of freezing the machine.
scope: universal
applies_to: []
tags: [resources, memory, shell]
params:
  risky_commands: the commands in this project that can use memory without bound
  memory_cap: the most memory such a command may use
requires: []
conflicts: []
related:
  - testing/every-test-run-has-a-timeout
  - testing/heavy-runs-off-the-workstation
enforced_by: []
status: draft
---

## Rule

These commands can use memory without bound: {{risky_commands}}. Always start them under a hard
limit of {{memory_cap}}, for example `( ulimit -v 4194304; <command> )` in a Unix shell, where the
number is in kilobytes. Use the project's wrapper script if it has one.
That limit holds for each process by itself: for a command that starts others, cap the whole group.

If a run hits the limit, report it. Do not raise the limit to get through.

When a new command turns out to behave this way, add it to the list and say which option or input
causes it.

## Why

A process that takes all the memory freezes the whole machine, and the user's other work with it.
Under a limit, the same fault is one failed command.

## Seen in practice

A shell linter told to follow sourced files analyzed each file again for every path that included
it. In a project with over 700 such references one process reached about 30 GB and froze the
machine. In a second project, two compilers could each pass 25 GB.

## Variants

The first source caps the linter at 2 GB with a wrapper script, which also warns when the dangerous
option is used. The second caps its compilers at 4 GB, and has the compiler itself refuse inputs
over a set size.

On Linux with systemd, `systemd-run --user --scope -p MemoryMax=4G -p MemorySwapMax=0 <command>` caps a
command together with everything it starts.

## Notes

Added in review (2026-12-23), not in the source: the limit for a whole group. A 400 MB program in a scope
of 100 MB was killed at once.

## Further reading

- [systemd.resource-control](https://man7.org/linux/man-pages/man5/systemd.resource-control.5.html):
  `MemoryMax` is the absolute limit for all processes of a unit.

## In other rule sets

- [unclebob/swarm-forge](../../research/4134--unclebob--swarm-forge--2026-12-23.md)
- [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice/blob/dbe0183e0a6aedd34db44ec1bcd9a458644e6b62/best-practice/claude-settings.md#L1287) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/linting-formatting.mdc
  locator: '"Never run shellcheck with -x"'
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: scripts/shellcheck-safe.sh
  locator: header comment
  origin: unknown
  backed_by: incident
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: 'Safety: Memory Limits'
  origin: unknown
  backed_by: incident
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .cursor/rules/qb64pe-compile.mdc
  locator: item 3
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/adrs/ADR-0018-compiler-execution-resource-limits.md
  locator: Policy
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/MEMORY_LIMITS.md
  locator: 'Critical: Always Set Memory Limits; Built-in Source Size Limits'
  origin: unknown
  backed_by: stated
```

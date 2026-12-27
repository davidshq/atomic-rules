---
number: 40
id: code/every-network-call-has-a-timeout
title: 'Timeouts: whatever can hang gets a time limit'
kind: rule
summary: Give each call that waits on a network, a lock or a device a time limit, and handle a timeout as its own case, apart from "the other side said no".
scope: universal
applies_to: []
tags: [network, errors]
params: {}
requires: []
conflicts: []
related:
  - code/retry-with-backoff
  - code/scheduled-runs-hold-a-lock
  - code/a-check-that-could-not-run-is-not-a-failure
  - testing/every-test-run-has-a-timeout
enforced_by: []
status: draft
---

## Rule

Every call that waits for something outside the program has a time limit: a request, a lookup, a ping, a
remote shell, a lock another program holds, a device, a mounted share. Take the limit from what the call
normally needs, so that it does not cut off slow but good answers. Handle a timeout separately from an
error answer, say in the message that it was one, and take the fallback path if there is one. Do not read
it as a negative answer.

In a shell script, put `timeout -k <grace> <seconds>` before the command. `-k` sends KILL to a command
that ignores the first signal. Exit code 124 means that the time ran out, and 137 that the command had to
be killed.

## Why

Many clients and commands wait without end by default. One service that does not answer then stops
the whole program, and a scheduled job piles up behind itself. A command that hangs reports nothing, so
nothing appears in the log.

## Seen in practice

A local command that lists kernel state blocked for more than 12 seconds while the system was busy,
and stopped a monitor that ran every minute.

## Notes

A process that is blocked inside the kernel cannot be ended even by KILL until that call returns.

Added in review (2026-12-23), not in the source: `-k` and exit code 137. Without `-k`, a command that
ignored the first signal ran to its own end.

Merged in review (2026-12-26): `bash/give-commands-that-can-hang-a-timeout` was folded into this atom, which
covered only network calls before.

## Further reading

- [Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/):
  how to choose the limit, and why a timeout does not mean that nothing happened.
- [timeout(1)](https://www.man7.org/linux/man-pages/man1/timeout.1.html): `--kill-after`, and what each exit status means.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/silent-failure-hunter.md#L48), in a list of missing error handling to look for:
  "no timeout or error handling around network/file/db paths"
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/mcp-builder/reference/node_mcp_server.md#L963), in a checklist for MCP servers: "All network operations handle timeouts
  and connection errors gracefully"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/reliability-reviewer.md#L13): "HTTP clients, database connections, or RPC calls without
  explicit timeouts will hang indefinitely when the dependency is slow"
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/design/mcp.md#L428), in the design of an MCP server: "Subprocesses and network calls receive
  explicit server-side timeouts."
- [steipete/agent-scripts](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/skills/create-cli/references/cli-guidelines.md#L182): "Use timeouts for network calls; allow configuration."

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Wrap Network Commands with Timeout'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/ISSUES_AND_TECH_DECISIONS.md
  locator: UDM Platform Constraints (What Doesn't Work or Isn't There)
  origin: unknown
  backed_by: incident
```

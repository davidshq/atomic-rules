---
number: 40
id: code/every-network-call-has-a-timeout
title: Every network call has a timeout
kind: rule
summary: Give each network call a time limit, and handle a timeout as its own case, apart from "the other side said no".
scope: universal
applies_to: []
tags: [network, errors]
params: {}
requires: []
conflicts: []
related:
  - code/retry-with-backoff
  - testing/every-test-run-has-a-timeout
enforced_by: []
status: draft
---

## Rule

Every call that waits for another machine has a time limit: a request, a lookup, a ping, a remote
shell. Take the limit from what the call normally needs, so that it does not cut off slow but good
answers. Handle a timeout separately from an error answer, and say in the message that it was one.

In a shell script, wrap the command in `timeout`, which returns 124 when the time is up.

## Why

Many clients and commands wait without end by default. One service that does not answer then stops
the whole program, and a scheduled job piles up behind itself.

## Further reading

- [Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/):
  how to choose the limit, and why a timeout does not mean that nothing happened.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/silent-failure-hunter.md#L48)
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/mcp-builder/reference/node_mcp_server.md#L963)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/reliability-reviewer.md#L13)
- [steipete/agent-scripts](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/skills/create-cli/references/cli-guidelines.md#L182)
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/design/mcp.md#L428) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Wrap Network Commands with Timeout'
  origin: unknown
  backed_by: stated
```

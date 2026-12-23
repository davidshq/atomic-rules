---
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
  - code/retries-are-bounded-and-only-for-transient-errors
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

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Wrap Network Commands with Timeout'
  origin: unknown
  backed_by: stated
```

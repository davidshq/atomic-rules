---
number: 32
id: code/circuit-breaker
title: 'Circuit breaker: stop calling a service that keeps failing'
kind: rule
summary: In a long batch, slow down when the failure rate rises, and after several bad batches in a row stop calling the service for a set time.
scope: universal
applies_to: []
tags: [http, rate-limit, retries]
params: {}
requires: []
conflicts: []
related:
  - code/retry-with-backoff
  - code/one-rate-budget-for-all-callers
enforced_by: []
status: draft
---

## Rule

A job that makes many calls to one service watches the share of calls that fail, over the last few
batches, not only each call.

- When the share rises, make the pause between calls longer, up to a maximum.
- After a set number of bad batches in a row, stop calling that service for a set time, then begin
  again at the normal pace.
- Count an empty answer where data is expected as a failure.

## Why

Retries deal with one failed call. When a service is refusing everything, retrying each call in turn
only multiplies the load and prolongs the block.

## Variants

The source counts a batch as bad at 20 percent failures, stops after three of them, and waits 10
minutes.

## Further reading

- [Circuit breaker](https://martinfowler.com/bliki/CircuitBreaker.html): the pattern behind this rule,
  with an example.

## In other rule sets

- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/docs/technical/middleware-protocol.md#L501)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/RATE_LIMIT_BEST_PRACTICES.md
  locator: 3. Adaptive throttling (batch fetchers); 4. Circuit breaker (batch fetchers)
  origin: unknown
  backed_by: stated
```

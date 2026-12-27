---
number: 80
id: code/retry-with-backoff
title: 'Retry with backoff: only transient errors, and a limited number of times'
kind: rule
summary: Retry only failures that can pass on their own, a fixed number of times with growing delays, and log the attempt, the limit and the delay.
scope: universal
applies_to: []
tags: [retries, network, logs]
params: {}
requires: []
conflicts: []
related:
  - code/circuit-breaker
  - safety/helper-scripts-bounded-retries
enforced_by: []
status: draft
---

## Rule

- Retry only what may succeed on its own: a dropped connection, a timeout, a rate limit, a server
  error. Do not retry a rejected request.
- After a timeout or a dropped connection, the first attempt may have taken effect. Retry a write only if
  doing it twice is harmless, or if it carries an idempotency key that the service honors.
- Limit the number of attempts, wait longer each time, and add some randomness. Follow a
  `Retry-After` header when there is one.
- Log each retry with the attempt, the limit and the delay.
- The error that reaches the retry logic must carry the status code. When you replace a raw request
  with the project's request helper, check that it does.
- Services differ in how they signal a rate limit: some answer 403 instead of 429. Record such a
  case where it is handled.

## Why

An endless retry turns a short outage into a load problem and hides the failure. A retry of a
permanent error only delays the report. A write that is repeated blindly can charge or create twice.

## Seen in practice

Moving several requests onto a shared helper would have switched off its rate-limit handling,
because the errors they threw carried no status code.

## Notes

`safety/helper-scripts-bounded-retries` is about scripts the agent writes to run beside a check;
this atom is about the product's own code. Not in the sources: the `Retry-After`
header.

Added in review (2026-12-23), not in the source: the bullet on repeating a write.

## Further reading

- [Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/):
  why retries add load, and why a write must be safe to repeat.
- [Idempotent requests](https://docs.stripe.com/api/idempotent_requests): an example of a service that
  accepts a key for this.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/cost-aware-llm-pipeline/SKILL.md#L173)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/swift.md#L75)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/reliability-reviewer.md#L12)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/plugin-dev/skills/mcp-integration/references/server-types.md#L284) (part)
- [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/blob/ff8913ca900023b4b50b7d0db54fb9c321d7d29f/skills/security-audit/RESOURCE-EXHAUSTION-AND-AVAILABILITY.md#L102) (part)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/references/checkpoints.md#L496) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/error-handling-standards.mdc
  locator: Retries
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Common Crawl - 403 treated as retryable (rate limiting)
  origin: unknown
  backed_by: incident
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: 'Scrapers - Custom fetch + makeRequest: errors need statusCode'
  origin: unknown
  backed_by: incident
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0007-error-handling-and-rate-limiting.md
  locator: Retry Logic
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/RATE_LIMIT_BEST_PRACTICES.md
  locator: 1. Treat 403 as rate limiting; 2. Exponential backoff with jitter
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: Customize Retry Logic for Non-Retryable Errors
  origin: unknown
  backed_by: stated
```

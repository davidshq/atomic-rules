---
number: 63
id: code/one-rate-budget-for-all-callers
title: One rate budget for all callers
kind: rule
summary: Count every call to a rate-limited service against one shared budget, stop before the limit is reached, and remember the wait across restarts.
scope: universal
applies_to: []
tags: [network, rate-limits]
params: {}
requires: []
conflicts: []
related:
  - code/retry-with-backoff
enforced_by: []
status: draft
---

## Rule

- All parts of the program that call the service go through one client, which keeps the remaining
  number of calls and the time of reset, read from the response headers.
- Pause while a small reserve is left. Do not wait for the refusal.
- After a refusal, wait as long as the service says.
- Store the reset time, so that a restarted process does not begin again at full speed.
- A service may have separate limits for its endpoints. Then keep one budget for each limit the service
  counts, not one for everything.
- A budget held in memory covers one process. When several processes share an account or an address,
  run one at a time or keep the budget where all of them can see it.
- Tell the user whether the service's limit or your own is the cause of the wait.

## Why

The service counts per account, not per feature. Parts that each keep to a limit of their own exceed
it together, and the background job uses up the calls that the user's click needed.

## Further reading

- [Rate limits for the REST API](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api):
  an example of the headers that report the calls left and the time of reset.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/security-and-hardening/references/hardening-patterns.md#L285)
- [steipete/agent-scripts](../../../research/7740--steipete--agent-scripts--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: docs/raindrop-api-best-practices.md
  locator: Be gentle (terms + rate limit); Retry, queue, and UX
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/RATE_LIMIT_BEST_PRACTICES.md
  locator: 5. Per-endpoint isolation; Multi-process warning
  origin: unknown
  backed_by: stated
```

---
number: 38
id: code/never-swallow-errors
title: Errors keep their cause and are never swallowed
kind: rule
summary: Never catch an error and drop it; handle and log it, or wrap it with context and rethrow, with the original as the cause.
scope: universal
applies_to: []
tags: [logs, silent-failures, diagnosis]
params: {}
requires: []
conflicts: []
related:
  - code/batch-failure-strategy
enforced_by: []
status: draft
---

## Rule

- Catch an error only where you can handle it or add to it. Never leave a catch block that neither
  handles, logs nor rethrows.
- Log an error once, in the layer that handles it. A layer that passes it on adds its context to the
  wrapped error instead; otherwise one failure is in the log several times.
- When you wrap an error, pass the original on: `new Error("...", { cause: err })`, or the
  language's equivalent.
- Log through the project's logger, with a message and a context object: the operation, the ids, the
  attempt. No secrets.
- A function that catches and logs still tells its caller that it failed.
- Secondary work, such as recording statistics about a failure, must not hide the first error when
  it fails as well.

## Why

A swallowed error turns a failure into a wrong result that is found much later, with nothing in the
log. A wrapped error without its cause says that something failed, but not what.

## Seen in practice

Three functions that save and clear checkpoints logged their errors and returned normally. Their
callers had no way to know that the operation had failed.

## Notes

Added in review (2026-12-23), not in the sources: log an error once, where it is handled. The rule used
to say "log it with context and rethrow".

## Further reading

- [Error: cause](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause):
  the property that carries the original error in JavaScript.
- [Go best practices](https://google.github.io/styleguide/go/best-practices.html): if you return an
  error, it is usually better to let the caller log it.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/error-handling/SKILL.md#L25): "every `catch` block must either handle, re-throw, or log"
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/julia.md#L28), in a review guide for Julia:
  "Swallowing exceptions with an empty `catch` block or rethrowing without context"
- [anthropics/claude-plugins-official](../../../research/50509--anthropics--claude-plugins-official--2026-12-23.md): "An error is never swallowed"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/reliability-reviewer.md#L14):
  "error handlers that log but don't propagate, return misleading defaults, or silently continue"
- [mcollina/skills](../../../research/2005--mcollina--skills--2026-12-23.md): "Errors keep their cause"
- [mitsuhiko/agent-stuff](../../../research/3270--mitsuhiko--agent-stuff--2026-12-23.md): "Errors are not swallowed; fail early"
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/error-handling/SKILL.md#L22): "never silently swallow errors"
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-onboard/SKILL.md#L82) (part): "`catch` blocks that swallow errors"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/review/specialists/cross-cutting.md#L32) (part): "Error handling that swallows exceptions (catch-all with just a log)"
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/references/common-bug-patterns.md#L77) (part): "empty `catch {}` or logs but doesn't rethrow/handle"

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/error-handling-standards.mdc
  locator: Structured logging; Errors and causes; Async functions
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/error-handling-local-standards.mdc
  locator: Logger; Caught errors; Optional stats tracking
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Checkpoints - saveCheckpoint/clearCheckpoint/clearAllCheckpoints propagate errors
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 14, Track Error State When Functions Log But Don't Exit
  origin: unknown
  backed_by: incident
```

---
id: code/errors-keep-their-cause-and-are-never-swallowed
title: Errors keep their cause and are never swallowed
kind: rule
summary: Never catch an error and drop it; handle it, or log it with context and rethrow, and pass the original as the cause when wrapping it.
scope: universal
applies_to: []
tags: [logs, silent-failures, diagnosis]
params: {}
requires: []
conflicts: []
related:
  - code/batch-jobs-state-their-failure-strategy
enforced_by: []
status: draft
---

## Rule

- Catch an error only where you can handle it or add to it. Never leave a catch block that neither
  handles, logs nor rethrows.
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

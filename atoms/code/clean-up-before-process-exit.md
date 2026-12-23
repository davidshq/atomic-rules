---
id: code/clean-up-before-process-exit
title: Clean up before process.exit
kind: rule
summary: In Node, `process.exit()` skips pending `finally` blocks and unwritten output; close and flush first, or set `process.exitCode` and let the program end.
scope: stack
applies_to: [nodejs]
tags: [shutdown]
params: {}
requires: []
conflicts: []
related:
  - code/shut-down-cleanly-on-a-signal
  - code/child-process-handlers-settle-once
enforced_by: []
status: draft
---

## Rule

Prefer `process.exitCode = 1` and let the program end by itself. If a script must call
`process.exit()`, it first closes its database and files and waits for the logger to write what it
holds.

- Put this in one helper that runs `main`, handles its error, cleans up and exits. Every script uses
  it.
- Work that runs in callbacks (a prompt, a stream) returns a promise, and `main` awaits it.
  Otherwise the cleanup runs while the work still goes on.

## Why

`process.exit()` ends the program at once. A `finally` around the call does not run, and the last
log lines, which would explain the failure, are lost.

## Notes

Setting `process.exitCode` was added in extraction. Both behaviors were tested in Node.

## Further reading

- [process.exit](https://nodejs.org/api/process.html): the call ends the process even with output still
  waiting to be written; setting `process.exitCode` is safer.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/STANDALONE_SCRIPT_LIFECYCLE.md
  locator: Rules; Async scripts with a manual `Promise` chain
  origin: unknown
  backed_by: incident
```

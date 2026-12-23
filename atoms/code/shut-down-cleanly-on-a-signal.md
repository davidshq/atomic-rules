---
id: code/shut-down-cleanly-on-a-signal
title: Shut down cleanly on a signal
kind: rule
summary: 'A program that holds connections or writes files handles SIGINT and SIGTERM: it cleans up, then exits; a second signal makes it exit at once.'
scope: universal
applies_to: []
tags: [shutdown]
params: {}
requires: []
conflicts: []
related:
  - code/clean-up-before-process-exit
  - bash/exit-traps-finish-and-keep-the-exit-code
enforced_by: []
status: draft
---

## Rule

A long-running program that holds connections, locks or half-written files handles SIGINT and
SIGTERM in one shared helper:

- stop taking new work, close what is open, write the log, then exit with a code that is not zero;
- exit even if the cleanup itself fails;
- on a second signal, exit at once.

## Why

In many languages, installing a handler removes the default exit. A cleanup that hangs or throws
then leaves a program that Ctrl+C no longer stops, and someone kills it the hard way, without any
cleanup.

## Notes

That a handler removes the default exit was tested in Node.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/STANDALONE_SCRIPT_LIFECYCLE.md
  locator: Signal handling (SIGINT / SIGTERM)
  origin: unknown
  backed_by: stated
```

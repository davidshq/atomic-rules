---
number: 31
id: code/child-process-handlers-settle-once
title: Child-process handlers act once and clean up
kind: rule
summary: A Node child process can emit both `error` and `exit`; guard side effects that must happen once, and remove its output listeners on `error` and `close`.
scope: stack
applies_to: [nodejs]
tags: [async, background-processes, memory]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When you spawn a child process and handle both `error` and `exit`:

- expect that both can fire for the same child. Put a flag in front of anything that must happen
  only once: adding a history record, writing a row, answering a request. Plain assignments need no
  flag;
- remove the `data` listeners you put on its output streams on `error` and on `close`, with
  `removeAllListeners("data")`. Do not do it on `exit`: the streams can still hold output then. Without
  the event name, the call also removes Node's own listeners;
- allow for output streams that are null, as they are with inherited stdio.

## Why

Handlers written as if only one of the two events could fire record the same run twice. In a
long-running server, each child whose listeners stay attached keeps its state in memory.

## Seen in practice

One job added its history record in both handlers, so that a crash could record the run twice. All
five services that spawned processes left their listeners attached after each run.

## Notes

Corrected in review (2026-12-23): the source removes the listeners on `exit`. In a test, output that a
grandchild wrote after the child's exit was lost that way.

## Further reading

- [Child process](https://nodejs.org/api/child_process.html): `exit` may or may not fire after `error`,
  and `close` comes only after the output streams have closed.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Process Services - Guard against double side effects from error+exit
  origin: unknown
  backed_by: incident
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Process Services - Clean up child stdout/stderr listeners on exit
  origin: unknown
  backed_by: incident
```

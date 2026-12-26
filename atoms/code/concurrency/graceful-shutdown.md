---
number: 45
id: code/graceful-shutdown
title: 'Graceful shutdown: on a signal, clean up and then exit'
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

- stop taking new work, close what is open, write the log, then exit. A service that was asked to stop
  and did so exits with 0, or systemd reports it as failed. A command that was interrupted before it
  was done exits with 128 plus the signal's number;
- exit even if the cleanup itself fails or takes too long: give it a time limit shorter than that of
  whatever stops the program;
- on a second signal, exit at once.

## Why

In many languages, installing a handler removes the default exit. A cleanup that hangs or throws
then leaves a program that Ctrl+C no longer stops, and someone kills it the hard way, without any
cleanup.

## Notes

That a handler removes the default exit was tested in Node.

Corrected in review (2026-12-23): the rule asked for a code other than zero in every case. In a test,
systemd marked a service that stopped with 1 or 143 as failed. The time limit was added as well.

## Further reading

- [Process, signal events](https://nodejs.org/api/process.html): in Node, a listener for a signal removes
  its default behavior, so the program must exit by itself.
- [Pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/): Kubernetes sends
  SIGTERM, and kills what still runs after 30 seconds by default.
- [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html): which
  exit codes and signals count as a clean exit.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/docker/context-profiles/complex-eval/cases3/production-ready/files/docs/production-bar.md#L17)
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/managed-agents-self-hosted-sandboxes.md#L106)
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/node/SKILL.md#L43)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/howto-preview-a-frontend.md#L49) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/STANDALONE_SCRIPT_LIFECYCLE.md
  locator: Signal handling (SIGINT / SIGTERM)
  origin: unknown
  backed_by: stated
```

---
number: 372
id: tooling/no-pipe-before-and-and-when-the-next-step-mutates
title: No pipe on the left of && when the right side changes something
kind: rule
summary: In `a | tail && b`, && sees tail's exit status, so b runs even when a failed; never chain a mutating step after a pipeline that way.
scope: universal
applies_to: []
tags: [shell, git, safety]
params: {}
requires: []
conflicts: []
related:
  - safety/check-before-resetting-shared-state
enforced_by: []
status: draft
---

## Rule

Never put a pipeline on the left of `&&` when the command on the right changes state. A pipeline's exit
status is its last command's, so in `git checkout X 2>&1 | tail -1 && git reset --hard Y` the reset
runs even when the checkout fails, because `tail` succeeded.

When a step must only run after a pipeline succeeds, do one of these:

- run the first command without the pipe and check it first;
- set `set -o pipefail` in the same shell;
- split the steps into separate calls and read each result.

## Why

The trap is invisible in the command line: the step on the left fails and the mutating step runs anyway.
Trimming output with `| tail` is a habit agents have, which makes the trap common.

## Seen in practice

An agent "tidying up" after a merge ran exactly that line in a shared environment. The checkout aborted,
the reset ran anyway, and it moved another session's branch. Nothing was lost only because that session
had already pushed.

## Further reading

- [bash(1)](https://man7.org/linux/man-pages/man1/bash.1.html): a pipeline returns the status of its last
  command unless `pipefail` is set.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/capy-install.md#L502): "the pipe's exit status replaces the doctor's"
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-test.md#L245) (part): "successful log filtering must not hide command"

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/no-vm-mutation-without-permission.mdc
  locator: last paragraph
  origin: unknown
  backed_by: incident
  date: 2026-08-23
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: no-vm-mutation-without-permission entry
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 41
  origin: unknown
  backed_by: incident
```

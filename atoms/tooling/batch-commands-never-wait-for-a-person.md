---
id: tooling/batch-commands-never-wait-for-a-person
title: Batch commands never wait for a person
kind: rule
summary: A command that works through many items, or runs in CI, asks nothing by default; questions and live views are options that must be turned on.
scope: universal
applies_to: []
tags: [scripts, automation]
params: {}
requires: []
conflicts: []
related:
  - workflow/timed-default-instead-of-a-blocking-question
  - code/batch-jobs-state-their-failure-strategy
enforced_by: []
status: draft
---

## Rule

A command meant for many items or for automation runs to its end without a question, a pager or a
live view. Its default for every choice is stated in its help and is the safe one. Interactive
behavior is an option, such as `--interactive`.

## Why

In CI or in an agent's shell nobody can answer. The command hangs until something stops it, and the
steps after the question, such as recording what was done, never run.

## Seen in practice

A deployment script ended by following a log and asking whether to record the deployment. Acceptance
runs hung, and the record stayed empty.

## Further reading

- [Command Line Interface Guidelines](https://clig.dev/): never require a prompt, skip prompting when
  the input is not a terminal, and offer `--no-input`.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 50
  origin: unknown
  backed_by: incident
```

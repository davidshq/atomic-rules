---
number: 358
id: tooling/batch-commands-never-wait-for-a-person
title: Batch commands never wait for a person
kind: rule
summary: When a command may run unattended, in CI, on a schedule or in an agent's shell, it asks nothing by default; questions and live views are options to turn on.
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

When you write a command that may run with nobody there to answer (in CI, on a schedule, in an agent's
shell), it runs to its end without a question, a pager or a live view. Its default for every choice is
stated in its help and is the safe one: for a destructive step, that is to stop with a message unless an
option such as `--yes` was given. Interactive behavior is an option, such as `--interactive`.

A command that only a person runs may ask.

## Why

In CI or in an agent's shell nobody can answer. The command hangs until something stops it, and the
steps after the question, such as recording what was done, never run.

## Seen in practice

A deployment script ended by following a log and asking whether to record the deployment. Acceptance
runs hung, and the record stayed empty.

## Notes

Narrowed in review (2026-12-24), on the library owner's decision: it covered every command for many
items. The destructive step and the last paragraph of the rule are not in the source.

## Further reading

- [Command Line Interface Guidelines](https://clig.dev/): never require a prompt, skip prompting when
  the input is not a terminal, and offer `--no-input`.

## In other rule sets

- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/feature-assess.md#L109)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 50
  origin: unknown
  backed_by: incident
```

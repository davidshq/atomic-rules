---
number: 25
id: code/avoid-race-conditions
title: 'Avoid race conditions: ask what can run during each await'
kind: rule
summary: For every `await` in code that reads, waits and then writes, ask what can run in the gap; keep work on one item in order and recheck before writing.
scope: universal
applies_to: []
tags: [async, races]
params: {}
requires: []
conflicts: []
related:
  - code/check-the-real-state-before-a-critical-action
  - web/cancel-the-request-that-was-overtaken
enforced_by: []
status: draft
---

## Rule

When you add an `await` to code that starts, stops or updates something, write down what else can
run during it. Then:

- run the handlers for one item (one file, one record) one after another, in the order in which
  their events came;
- after waiting, check that the session or the version you began with is still the current one, and
  drop the write if not;
- let a second call that arrives during the first join it and wait for its result, instead of
  returning early;
- read a value only after the writes to it that are already waiting are done.

## Why

Code with `await` reads as if it ran in one piece, but anything can happen at each one. A fix that
adds a wait to close one gap often opens another.

## Seen in practice

A wait added to finish pending writes before a session ended let a new session begin in the middle
of the teardown and lose its data. A property test had found the first fault, and a code review
found the second.

## Notes

Tested 2026-12-23 on a copy of the source repo with Cursor (Auto): 8 of 10 fixes lost data without
this rule, 0 of 10 with it. Claude Code and Codex made no such mistake without it, in 5 runs each.

## Further reading

- [require-atomic-updates](https://eslint.org/docs/latest/rules/require-atomic-updates): shows how a
  value read before an `await` and written after it loses an update.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: Lessons from the defects
  origin: unknown
  backed_by: incident
```

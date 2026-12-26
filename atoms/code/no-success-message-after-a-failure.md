---
number: 59
id: code/no-success-message-after-a-failure
title: No success message after a failure
kind: rule
summary: Report success only where the operation succeeded, return a failure the caller can see, and log what this path really did, fallbacks included.
scope: universal
applies_to: []
tags: [errors, logging]
params: {}
requires: []
conflicts: []
related:
  - code/users-see-a-plain-message-not-the-raw-error
enforced_by: []
status: draft
---

## Rule

- Write a success message only in the branch where the operation succeeded. After logging a failure,
  return; do not fall through to the line that announces success.
- A function that shows or logs an error still tells its caller that it failed, so that the caller
  does not announce success either.
- A script that runs another in a loop records an exit status other than zero. Do not discard it
  with `|| true`.
- The message describes what was really done. When a function can do its work in more than one way,
  each way logs its own message, which names the operation that ran and how much it affected. If a
  fallback was used, say so.

## Why

A log that says "saved" after a failed save sends whoever investigates in the wrong direction, and a
test that looks for the success message passes. During an incident the log is all there is: if it calls
a restart of everything a repair of one item, the reader looks for the cause in the wrong place.

## Seen in practice

A function logged that it could not write its state file and then, on the next line, logged that the
state was set. In a second project, a snapshot step showed an error and returned normally, so its
caller announced success beside it.

In the first project, a log said "surgical cleanup completed" for one connection when the fallback had
reloaded all of them.

## Notes

Merged in review (2026-12-23): `code/a-log-line-says-what-was-done` was folded into this
atom.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 16, Don't Log Success When Operations Fail; lessons 14, 20a and 29
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: Lessons from the defects, "A failure must reach the caller"
  origin: unknown
  backed_by: incident
  date: 2026-09-20
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 29, Log Messages Must Accurately Reflect the Operation Performed
  origin: unknown
  backed_by: incident
```

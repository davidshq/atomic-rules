---
number: 331
id: testing/run-the-manual-scenarios-that-are-due
title: Run the manual scenarios that are due
kind: procedure
summary: List the manual scenarios whose code changed since their last run, agree on a sample, drive each to its end, and record only what was covered.
scope: universal
applies_to: []
tags: [manual-testing, tracking]
params:
  status_command: the command that lists the scenarios that are due
  tracking_file: the file that records when each scenario was last run
requires: []
conflicts: []
related:
  - testing/keep-manual-scenarios-mapped-to-code
  - testing/sample-browser-checks-per-batch
  - testing/record-only-the-coverage-actually-run
  - testing/checks-perform-the-key-action
  - testing/compare-with-the-old-version-before-calling-it-a-regression
enforced_by: []
status: draft
---

## Steps

When the user asks for a manual test pass, or before a release:

1. Run `{{status_command}}`. If many scenarios are due, propose a sample that covers the changed
   areas, and name what it leaves out.
2. Drive each scenario in the running app to its end. Do the action itself, on disposable data;
   opening the dialog is not enough.
3. If the result differs from what is written, compare it with an earlier version first. Then say
   whether it is a regression, an old defect or a wrong expectation.
4. Update `{{tracking_file}}` before you start the next scenario: the time in UTC from the system
   clock, the result (pass, pass with fixes, fail or blocked), and what was and was not covered. Do
   not touch the entries you did not run.
5. If a scenario is blocked, log why and go on to the next one.
6. If you had to open a source file to explain a result, add it to that scenario's paths.
7. Report the results, the failures first, and what is still due.

## Why

A checklist is only worth what its record says. A date on a scenario that was half run hides the gap
until the next release, and an entry written at the end of a long pass is written from memory.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/manual-testing/SKILL.md
  locator: whole skill
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/manual-testing-timestamps.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
```

---
id: testing/pass-on-rerun-is-reported-in-one-line
title: A failure that passes when run again alone is reported in one line
kind: rule
summary: A test that failed in the suite, passes alone and did not crash is reported in one line; do not list it as flaky or propose troubleshooting it.
scope: universal
applies_to: []
tags: [flaky-tests, reporting]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/testing.md
    locator: '"A failure that passes when run again alone, and did not crash, needs nothing"'
    origin: user
    backed_by: stated
    date: 2026-12-08
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: .claude/skills/release/SKILL.md
    locator: 'section 6: "a failure is run again alone before it is treated as real"'
    origin: unknown
    backed_by: stated
---

## Rule

Run a failure again alone before treating it as real. If it then passes, and it did not crash, report
it in one line with the run's result. Do not list it as flaky, propose troubleshooting it, or add it
to a known-failures list.

What still needs attention: a failure that also fails alone, a crash (even one that passes alone), and
a failure that makes the run as a whole fail.

## Why

Where the runner already retries and forgives such a failure, writing it up costs the user reading
time and changes nothing.

## Notes

This fits a suite whose runner retries, on a machine where timing varies. A project that treats every
intermittent failure as a bug to hunt will decide the other way.

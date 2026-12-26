---
number: 310
id: testing/never-weaken-a-check-to-make-it-pass
title: Never weaken a check to make it pass
kind: rule
summary: When a test, property, scenario or visual comparison fails, fix the code or report the gap; never edit, loosen or mask the check so the new behavior passes.
scope: universal
applies_to: []
tags: [regressions, honesty]
params: {}
requires: []
conflicts: []
related:
  - testing/do-not-weaken-the-product-to-pass-a-test
  - workflow/preserve-behavior-unless-authorized
  - testing/prove-a-new-check-can-fail
  - workflow/finish-the-batch-not-a-slice
  - testing/confirm-a-red-before-blaming-the-code
enforced_by: []
status: draft
---

## Rule

When a check fails after your change, the change is suspect, not the check. Do not:

- rewrite a test or a manual test scenario so that it describes the new behavior;
- delete or skip a test because it fails;
- loosen a property, an assertion or a generator until it passes, without understanding the
  counterexample it printed;
- raise a visual comparison's tolerance, or mask the area that changed, to accept an unexplained
  difference;
- accept new baselines because the fixture they run against is missing or has drifted. That is a
  setup failure: fix the fixture.

If you cannot make the code match the old behavior, leave the work incomplete, say which check still
fails and why, and let the user decide. Changing a check is right only when the user has authorized
the behavior change it records, and then only for the tests that change covers.

That includes raising a timeout, adding a retry or reordering specs to make a red go away. Make the
assertion wait for the right thing instead.

## Why

A check is the record of what the code is meant to do. Edited to match the code, it records whatever
the code now does, and the regression it caught is gone without anyone deciding to accept it.

## Further reading

- [Software Engineering at Google, Unit Testing](https://abseil.io/resources/swe-book/html/ch12.html): when a
  change to the code should change a test, and when not.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Scope and change control, second bullet's sub-bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Property-based tests, "Never fix a failing property by loosening it"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Routine visual regression checks
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/e2e-sweep-discipline.mdc
  locator: third paragraph
  origin: unknown
  backed_by: incident
  date: 2026-08-24
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/test.mdc
  locator: Tests, second bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: 'E2E flaky tests: fix the test over increasing timeouts'
  origin: unknown
  backed_by: stated
```

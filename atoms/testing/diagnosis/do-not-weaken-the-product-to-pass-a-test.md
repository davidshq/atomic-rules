---
number: 280
id: testing/do-not-weaken-the-product-to-pass-a-test
title: Do not weaken the product to make a test pass
kind: rule
summary: Never drop validation, a required field, an accessibility attribute or a safeguard so that a test passes; fix the test, or the real defect it found.
scope: universal
applies_to: []
tags: [regressions, e2e, validation]
params: {}
requires: []
conflicts: []
related:
  - testing/never-weaken-a-check-to-make-it-pass
  - code/no-test-hooks-in-production-code
enforced_by: []
status: draft
---

## Rule

When a test fails, first decide which side is wrong: the test or the behavior.

- If the behavior is wrong, fix the product code at the cause.
- If the behavior is right, fix the test: scope its locator, drive the form the way a user would, or
  assert what the product really does.
- Never remove a `required` or `aria-*` attribute, loosen validation or take out a safeguard so that
  a test can get past it.
- If you cannot tell which side is wrong, ask.

## Why

A failing browser test is often blocked by the very behavior users rely on, and removing that
behavior is the shortest way to green. The suite then passes, and the product has lost a protection
that no test will miss.

## Seen in practice

A form field lost its `required` attribute so that a browser test could submit the form. The shared
rule against this already existed, and the project repeated it locally, with the example, because it
had been broken.

In a second source, a test expected five images and got four. The code left one kind out on purpose,
as a comment said, so the test was corrected and not the code.

## Notes

The other half of `testing/never-weaken-a-check-to-make-it-pass`: that one protects the test from
the code, this one the code from the test.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/dos-and-donts-local-standards.mdc
  locator: Don't (app), last bullet
  origin: unknown
  backed_by: incident
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/engineering-standards.mdc
  locator: Tests and production code
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/dos-and-donts-standards.mdc
  locator: Don't, last bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Testing - Test expectations vs implementation intent
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/project-conventions.mdc
  locator: '"DO NOT FIT CODE TO TESTS"'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/update-related-tests.mdc
  locator: What to update, item 3
  origin: unknown
  backed_by: stated
```

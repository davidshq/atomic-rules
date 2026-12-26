---
number: 278
id: testing/cover-a-change-with-the-right-tests
title: Cover a change with the right tests
kind: procedure
summary: For changed or selected code, find the existing tests, decide whether new ones are warranted, write them in the project's style, and run them.
scope: universal
applies_to: []
tags: [coverage, regressions]
params: {}
requires: []
conflicts: []
related:
  - testing/new-logic-ships-with-its-test
  - testing/test-at-the-layer-that-can-see-the-behavior
  - testing/update-every-test-of-changed-behavior
  - testing/regression-test
  - testing/review-the-tests-you-changed
enforced_by: []
status: draft
---

## Steps

When the user asks for tests for a change or for some code:

1. Find what needs testing from the diff or the selection, and list the behaviors, not the
   functions.
2. Search for the tests that already cover it. Run them first, so that you know what passed before
   you added anything.
3. Decide for each behavior whether a test is warranted. Simple accessors and assignments do not
   need one; say what you left out.
4. Write the tests in the style, framework and folder the project already uses: the normal case, the
   limits, the errors, and whatever this change could have broken. Name each test after the
   situation and the result.
5. Replace only outside dependencies with mocks.
6. Run the new tests and those from step 2, and report the results.

If the project has no test framework, ask before you add one.

## Why

Asked for tests, an agent tends to produce many small ones for the code that is easiest to test, in
a style of its own. Starting from the behaviors and the existing suite puts them where a failure
would mean something.

## Notes

Added here, not in the source: listing behaviors, and running the existing tests before writing.

## Further reading

- [Software Engineering at Google, Unit Testing](https://abseil.io/resources/swe-book/html/ch12.html): test
  behaviors, not methods.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-work/references/implementation-loop.md#L8)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/adoption-guide.md#L90) (part)

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .claude/commands/test.md
  locator: whole command
  origin: unknown
  backed_by: stated
```

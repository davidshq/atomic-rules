---
number: 521
id: testing/expected-values-come-from-elsewhere
title: An expected value never comes from the code under test
kind: rule
summary: Take the expected value in a test from the spec, a worked example or a known result, never from the same calculation as the code or from its output.
scope: universal
applies_to: []
tags: [unit-tests, assertions]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-a-new-check-can-fail
  - testing/golden-files-change-only-on-purpose
  - testing/property-based-tests
enforced_by: []
status: draft
---

## Rule

Take the expected value in a test from a source other than the code it tests: the spec, an example worked out
by hand, a known result, or an independent tool. Write it as a literal, such as `expect(total).toBe(107.5)`.

- Do not compute it with the code's own formula, helpers or constants. `expect(add(a, b)).toBe(a + b)`
  repeats the code.
- Do not run the code and paste its output as the expected value, unless you first check that output
  against another source.
- If you cannot say where the right value would come from, ask the user what the code should do.

This does not forbid a property that holds for every input, such as "decoding what was encoded gives the
original", or a test that records today's behavior before a refactoring. Say in the test that it records
behavior and does not claim that it is right.

## Why

A test that repeats the calculation agrees with the code whatever the code does. If the formula is wrong, both
are wrong in the same way and the test passes, so it adds confidence and checks nothing.

## Sources

```yaml
- repo: mattpocock/skills
  commit: 688f28b1fffc
  path: skills/engineering/tdd/SKILL.md
  locator: the "Tautological" anti-pattern
  origin: unknown
  backed_by: stated
- repo: obra/superpowers
  commit: 522986dabe61
  path: skills/test-driven-development/writing-good-tests.md
  locator: Confirm the expected value is derived without the code under test
  origin: unknown
  backed_by: stated
```

---
id: code/report-every-error-not-just-the-first
title: Report every error, not just the first
kind: rule
summary: A compiler, validator or importer collects the errors it finds and carries on, and a test asserts that one bad input yields several of them.
scope: universal
applies_to: []
tags: [errors, parsing]
params: {}
requires: []
conflicts: []
related:
  - code/batch-jobs-state-their-failure-strategy
enforced_by: []
status: draft
---

## Rule

A program that checks input (a parser, a validator, an importer) notes each error with its position,
recovers and goes on. It reports them all at the end and fails. Test it with input that has several
faults, and assert that each is reported.

## Why

If it stops at the first error, the user needs one run for each mistake. An agent does too, and pays
for every round.

## Notes

The remark about agents was added in extraction.

## Further reading

- [Parsing expressions](https://craftinginterpreters.com/parsing-expressions.html): how a parser recovers
  and goes on, without reporting false errors that follow from the first.

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/TESTING.md
  locator: Error Recovery Tests
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/adrs/ADR-0011-error-handling.md
  locator: Error Recovery; Rationale
  origin: unknown
  backed_by: stated
```

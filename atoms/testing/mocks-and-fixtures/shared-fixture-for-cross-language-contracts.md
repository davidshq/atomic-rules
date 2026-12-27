---
number: 335
id: testing/shared-fixture-for-cross-language-contracts
title: 'Contract test: one shared fixture for a format two languages share'
kind: rule
summary: When code in two languages must agree on a format, check in one fixture that both test suites read; changing either side then fails one of them.
scope: universal
applies_to: []
tags: [contracts, fixtures, contract-testing]
params: {}
requires: []
conflicts: []
related:
  - testing/property-tests-for-crisp-invariants
enforced_by: []
status: draft
---

## Rule

When a format crosses a language boundary (a backend exporter and a frontend importer, a server
payload and a client parser), check in one fixture file of cases that both test suites read. One
suite asserts that its side still produces the fixture; the other asserts that its side reads it
correctly.

When you change either side, update the fixture by regenerating it from the producing code, review
the fixture's diff to confirm the change was intended, and run both suites.

## Why

Each side's own tests pass while the two drift apart. A shared fixture is the contract written down:
any change to either side fails one of the two tests. It is also cheaper than adding a property-testing
library to the second language.

## Variants

In the source, a JSON file of CSV cases is read by the Ruby exporter's tests and the JavaScript
importer's tests.

## In other rule sets

- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/docs/technical/sdks-and-packages.md#L45) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Tests, JavaScript, "Cross-language contracts (Ruby ↔ JS)"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Property-based tests, contracts bullet
  origin: unknown
  backed_by: stated
```

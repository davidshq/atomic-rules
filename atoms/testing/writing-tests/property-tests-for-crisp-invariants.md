---
number: 318
id: testing/property-tests-for-crisp-invariants
title: Property-based tests for pure code with a crisp invariant
kind: rule
summary: A pure function with a clear invariant (round trip, aggregation, ordering) gets a property test; each shrunk failure is pinned as an example.
scope: universal
applies_to: []
tags: [property-based-testing]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-a-new-check-can-fail
  - testing/never-weaken-a-check-to-make-it-pass
  - testing/shared-fixture-for-cross-language-contracts
enforced_by: []
status: draft
---

## Rule

When you add or materially change a pure function whose behavior can be stated as "for all inputs, X
holds", add or extend a property test for it beside its example tests.

- **Good fits:** round trips (`parse(serialize(x))` equals `x`), aggregations (bounds, order
  independence), payload builders (one output per input, order kept, input not mutated), ordering and
  concurrency helpers.
- **Poor fits:** UI controllers, DOM rendering, anything that needs heavy mocking, and code whose only
  oracle would be a reimplementation of itself. Use examples there.
- Generators describe the real input domain. For text that crosses a file or network boundary,
  include hostile values: delimiters, quotes, line breaks, formula prefixes, unicode. Do not narrow a
  generator to make a property pass.
- When a property fails, reproduce it from the printed seed, fix the code, and add the shrunk
  counterexample as a plain example test so that it stays pinned.
- Keep the default number of runs, so the suite stays fast enough for mutation testing to rerun it.

## Why

Example tests check the cases someone thought of. A property checks the invariant against inputs
nobody thought of, and the shrunk counterexample hands over the smallest failing case.

## Further reading

- [fast-check: What is Property-Based Testing?](https://fast-check.dev/docs/introduction/what-is-property-based-testing/):
  properties next to example tests.
- [fast-check: reading a test report](https://fast-check.dev/docs/tutorials/quick-start/read-test-reports/):
  running a failure again from its seed.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/fsharp-testing/SKILL.md#L257)
- [ghostty-org/ghostty](https://github.com/ghostty-org/ghostty/blob/3b9972e41e7644502d808d324c3ba61697d490cd/src/terminal/compress/AGENTS.md#L29)
- [KentBeck/BPlusTree3](https://github.com/KentBeck/BPlusTree3/blob/ca80e4d85a99cd0af2effe717f709d43e80403bc/.claude/system_prompt_additions.md#L131) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Tests, JavaScript, "Property-based tests (fast-check)"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Property-based tests (fast-check)
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: The rules, rule 3
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/TESTING.md
  locator: Property-Based Tests
  origin: unknown
  backed_by: stated
```

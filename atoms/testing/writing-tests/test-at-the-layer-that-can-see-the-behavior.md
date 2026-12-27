---
number: 340
id: testing/test-at-the-layer-that-can-see-the-behavior
title: Test at the layer that can see the behavior
kind: rule
summary: Behavior a simulated DOM cannot run (layout, scrolling, observers, focus traps) needs a real-browser test; a cosmetic style tweak needs no new one.
scope: stack
applies_to: [web]
tags: [e2e, layers]
params: {}
requires: []
conflicts: []
related:
  - testing/new-logic-ships-with-its-test
  - testing/mocks-return-a-fresh-object-per-call
enforced_by: []
status: draft
---

## Rule

- Unit tests in a simulated DOM cover state and handlers. Behavior the simulation does not perform
  (sticky or scrolling layout, intersection and resize observers, focus traps, which of nested dialogs an
  Escape closes) gets a real-browser assertion in the same change.
- Mocking the browser property the behavior depends on (setting `scrollTop` by hand) is not coverage of
  that behavior.
- The counterweight: do not demand a new browser test for a hover style or a one-line CSS change.

## Why

A unit test that stubs the very thing under test passes whatever the code does. A browser test for every
change is the opposite failure: it is slow, and a cosmetic tweak gives it nothing to check.

## Seen in practice

"Prefer browser tests" alone pushed agents to ask for an end-to-end test for every cosmetic tweak, so
the counterweight was added.

## Notes

Added in review (2026-12-22), not in the source: the second sentence of the Why.

## Further reading

- [Fowler: The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html): how many
  tests to have at each level, and why.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/browser-testing-with-devtools/SKILL.md#L289)
- [unclebob/swarm-forge](../../../research/4134--unclebob--swarm-forge--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/testing-patterns.mdc
  locator: jsdom vs Playwright paragraph
  origin: unknown
  backed_by: incident
  date: 2026-06-07
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: testing-patterns entry
  origin: unknown
  backed_by: incident
```

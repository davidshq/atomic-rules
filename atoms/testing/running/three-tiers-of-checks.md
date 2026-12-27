---
number: 350
id: testing/three-tiers-of-checks
title: Three tiers of checks, each at its own moment
kind: rule
summary: Run targeted tests while working, the quick suite before handing files over, and the full suite at a merge; say what ran, what stood and why.
scope: universal
applies_to: []
tags: [test-runs, handover]
params:
  targeted: the command for tests of what was touched
  quick: the quick suite
  full: the full suite
requires: []
conflicts: []
related:
  - testing/large-runs-once-at-the-end-of-a-change
enforced_by: []
status: draft
---

## Rule

- While working, run `{{targeted}}` on what you touched.
- Before handing files over to be staged, run `{{quick}}` in the background.
- `{{full}}` runs before a merge into the main branch, on the commit that will be merged, and only then.
  Say how long it will take before starting it. A branch that is not being merged gets no full run of
  its own; its tasks say "at the next merge", never "after the commit".

With each handover, say what ran, what was left standing from an earlier run, and why that is enough.

Write down, in one table, exactly what each layer runs: the push hook, the pull-request wrapper, CI.
List the exact specs a gate runs rather than describing them, and keep that list in one place.

## Why

Each tier answers a different question at a different cost. Running the full suite after every edit
wastes the user's time; running only targeted tests before a merge misses what the edit broke
elsewhere. Saying what ran lets the user judge the handover without asking.

## Seen in practice

Where each layer ran a different subset, treating any one as full coverage led either to under-testing
(assuming CI ran every browser spec) or to over-testing. The same project's documents gave three
different counts for the same gate.

## In other rule sets

- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/docs/engineering/implement.md#L38)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-code-fixer.md#L134) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: rule 6, opening paragraph
  origin: user
  backed_by: stated
  date: 2026-12-06
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/testing/TESTING.md
  locator: Gate layers (do not conflate); Integration-gate subset
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"No extra just merge or just full…", first bullet'
  origin: user
  backed_by: incident
  date: 2026-12-16
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Verification, first two bullets
  origin: unknown
  backed_by: stated
  date: 2026-09-23
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/testing.mdc
  locator: '"Run relevant tests for your changes"'
  origin: unknown
  backed_by: stated
```

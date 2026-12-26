---
number: 307
id: testing/mutation-testing-runs-incrementally
title: Mutation testing runs incrementally
kind: rule
summary: Run mutation testing only on what changed, against the remote main branch, keeping the incremental cache; a full run only for a first baseline, and say so.
scope: universal
applies_to: []
tags: [mutation-testing, machine-time]
params:
  trunk: the remote-tracking trunk branch, such as origin/main
requires: []
conflicts: []
related:
  - testing/large-runs-once-at-the-end-of-a-change
  - testing/mutation-score-floor-in-ci
  - testing/prove-a-new-check-can-fail
enforced_by: []
status: draft
---

## Rule

- Keep the mutation tool's incremental mode on, and keep its cache. Do not delete the cache or force a
  full run unless the user asks, apart from the documented re-check of a single file.
- Where the tool selects subjects by a diff, compare against the remote trunk branch, `{{trunk}}`, never
  the local trunk branch, which may be stale.
- After a test-only edit, re-run just the subjects that had survivors, not whole subjects again.
- The cache does not notice every change: StrykerJS misses changes in files that are neither mutated nor
  tests, such as a shared helper, the settings or a new package version. After such a change, force a
  re-check of the affected files only, and say that the other results may be out of date.
- A full run is for a first baseline of code that has none, and you say that it is one.
- Triage survivors file by file, as missing tests or dead code; do not chase a 100% score.

## Why

Mutation testing reruns the tests once per mutant, so a full run takes hours and can crash partway,
losing its results. Incremental runs keep the cost in proportion to the change.

## Variants

The source uses StrykerJS (`incremental: true`, cache file under `tmp/`) and Mutant
(`--since origin/main`, which has no cross-run cache, hence the re-run-survivors rule).

## Notes

Added in review (2026-12-23), not in the source: what the cache does not notice.

## Further reading

- [Stryker: incremental mode](https://stryker-mutator.io/docs/stryker-js/incremental/): how it works, and which changes
  it does not notice.

## In other rule sets

- [unclebob/swarm-forge](../../../research/4134--unclebob--swarm-forge--2026-12-23.md)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/port/references/porting-playbook.md#L25) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Tests, JavaScript, "Mutation testing is always incremental"; Tests, Rails, Ruby mutation testing
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: StrykerJS mutation testing
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/testing-standards.mdc
  locator: Mutation testing (Stryker)
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: CLAUDE.md
  locator: Mutation Testing
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: CLAUDE.md
  locator: Mutation Testing
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: CLAUDE.md
  locator: Mutation Testing
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/TESTING.md
  locator: Mutation Testing
  origin: unknown
  backed_by: stated
```

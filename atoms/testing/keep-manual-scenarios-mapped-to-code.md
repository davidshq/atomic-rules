---
number: 294
id: testing/keep-manual-scenarios-mapped-to-code
title: Keep manual test scenarios mapped to the code they exercise
kind: rule
summary: Each manual scenario lists the paths it exercises and when it last ran; a script reports what is due, and the agent runs due scenarios.
scope: universal
applies_to: []
tags: [manual-testing, tracking, coverage]
params:
  status_command: the command that reports due scenarios
  max_age: how long a scenario stays fresh
requires: []
conflicts: []
related:
  - testing/manual-checklists-are-a-regression-suite
  - testing/record-only-the-coverage-actually-run
  - testing/sample-browser-checks-per-batch
  - docs/code-change-updates-its-docs-in-the-same-change
enforced_by: []
status: draft
---

## Rule

Keep the manual test scenarios as numbered prose, and beside them a tracking file with an entry per
scenario: the source paths it exercises, when it was last driven end to end, the result, and notes.

- Before starting work that touches a tracked path, and when asked for a manual pass, run
  `{{status_command}}`. It lists scenarios never run, older than {{max_age}}, or whose paths changed
  since they last ran, committed or not.
- After changing code, check whether any tracked paths match your diff.
- A scenario that is due only because of its age is yours to run, not just to report: drive it in the
  same session and update the tracker. When many are due, propose a sample first, and name what it
  leaves out.
- When a scenario's code moves or a new one is added, update its paths. The tracker is only as useful
  as its mappings.
- A source file you had to open to explain a row goes on that row's path list. A new top-level
  component file or folder is assigned to an area in the same change; one that no row lists never
  marks anything due.

## Why

Manual scenarios rot silently: the code under them changes and nobody notices the scenario was never
run against the new version. Mapping them to paths turns "what should I re-check?" into a command, and
having the agent act on what is due keeps the list from becoming a report nobody reads.

## Notes

The sources compare uncommitted files by modification time, and say so: a checkout, stash, rebase or
fresh clone rewrites that time with no content change, so a walked scenario can show as due again, and
tools that preserve timestamps can hide changes.

Changed in review (2026-12-23), not in the sources: the sample when many scenarios are due, to agree with
`testing/run-the-manual-scenarios-that-are-due`.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Manual testing tracker, first four bullets
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/manual-testing/SKILL.md
  locator: Files; Finding what's due
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Manual testing tracker
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/manual-testing-docs.mdc
  locator: first paragraph, new component files
  origin: unknown
  backed_by: incident
  date: 2026-07-09
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/manual-testing-timestamps.mdc
  locator: source files opened during a walk
  origin: unknown
  backed_by: incident
  date: 2026-08-30
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: manual-testing-docs and manual-testing-timestamps entries
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: scripts/manual-test-status.mjs
  locator: header comment
  origin: unknown
  backed_by: stated
```

---
number: 271
id: testing/checks-perform-the-key-action
title: A check of a flow performs its key action
kind: rule
summary: An end-to-end test or manual check of a changed flow carries out the action that matters (save, share, import, rate), not only opening its dialog.
scope: universal
applies_to: []
tags: [e2e, manual-testing, coverage]
params: {}
requires: []
conflicts: []
related:
  - testing/record-only-what-ran
  - testing/clean-up-shared-test-data
enforced_by: []
status: draft
---

## Rule

A test or manual check of a changed flow performs its key action and checks the result: the share is
made, the record saved, the import finished, the score updated after a rating. Opening the dialog and
seeing it render is not coverage of the flow. If no existing test does the key action, add or extend
one.

For a manual check, drive the action on disposable data (a scratch record or a clone). If the action also
reaches outside, such as an e-mail or a payment, point it at a test account; if you cannot, ask first. If
the action is blocked and you can only open the dialog, say so in the record of what was checked.

## Why

Most regressions are in what happens on submit: the request, the save, the refresh. A check that stops
at the open dialog passes while the feature is broken.

## Notes

Added in review (2026-12-27), not in the sources: actions that reach outside.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Tests, E2E (Playwright), fourth bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/manual-testing/SKILL.md
  locator: Driving scenarios
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: rules.tasks, first rule
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Verification, "A user-visible feature is done only after it has been used end to end"
  origin: unknown
  backed_by: stated
  date: 2026-09-23
```

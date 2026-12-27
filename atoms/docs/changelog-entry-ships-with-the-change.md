---
number: 115
id: docs/changelog-entry-ships-with-the-change
title: The changelog entry ships with the change
kind: rule
summary: Add the changelog entry in the step that finishes the change, when it is archived or committed; never claim unfinished work shipped.
scope: universal
applies_to: []
tags: [changelog, documentation, release]
params: {}
requires: []
conflicts: []
related:
  - docs/dev-log-only-what-changes-a-later-decision
  - docs/code-change-updates-its-docs-in-the-same-change
  - docs/single-source-of-truth
  - docs/one-changelog-per-audience
  - meta/place-each-convention-by-when-it-must-fire
enforced_by: []
status: draft
---

## Rule

- Add the changelog entries in the same step that finishes the change: when its plan is archived, or in
  the same commit when there is no plan.
- Do not say that unfinished work shipped. Use an "Unreleased" heading or wait. Do not refer to to-do
  lists or open items either: the changelog records completed work only.
- Record a fix only after you have checked that it works. Otherwise the entry has to be taken out again
  when the fix fails.
- Skip pure refactors, tests, tooling and spec-only changes.
- Entries are dated and append-only; earlier ones are not rewritten.

## Why

A changelog written later from memory misses things.

## Variants

Where one workspace holds several repos or packages, each with its own changelog, the entry goes in
the changelog of the one whose files changed.

## Notes

Load this rule always, not only for changelog paths: its trigger is an action, not a file. In the source,
scoped to paths, a code-only commit never loaded it.

## Further reading

- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/): a changelog is for people. It disagrees on
  append-only: improving old entries is fine.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/git-workflow-and-versioning/SKILL.md#L316)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/docker/context-profiles/complex-eval/cases3/production-ready/files/docs/production-bar.md#L21)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/CLAUDE.md#L385)
- [steipete/agent-scripts](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/AGENTS.MD#L23)
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/.pi/prompts/pr.md#L12) (opposite): pull requests must leave the changelog alone; the maintainer
  adds the entry when merging.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/changelogs.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-08-10
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/changelog/README.md
  locator: file table and where-does-a-change-go table
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: openspec/config.yaml
  locator: operations.archive.guidance, second item
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/documentation-standards.mdc
  locator: Changelogs
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .cursor/rules/project-standards.mdc
  locator: Documentation (this package)
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/prep-for-commit.md
  locator: first bullet
  origin: user
  backed_by: stated
- repo: davidshq/iforgot2
  commit: 5772a58fa856
  path: .cursor/rules/keep-changelog.mdc
  locator: whole rule
  origin: user
  backed_by: stated
- repo: davidshq/ruledex-store
  commit: 0b354060d794
  path: osc/hello-ltr/.cursor/commands/prepare-for-commit.md
  locator: first bullet
  origin: user
  backed_by: stated
```

---
number: 373
id: tooling/one-definition-of-what-gets-checked
title: One definition of what gets checked
kind: rule
summary: The linter config, the commit hook, CI and the local check command read one shared definition of which files and steps are checked, instead of copies.
scope: universal
applies_to: []
tags: [lint, ci, hooks]
params: {}
requires: []
conflicts: []
related:
  - meta/state-each-rule-once
  - tooling/versioned-pre-commit-hook-installed-by-setup
  - testing/run-the-commit-hook-checks-before-handing-over
  - tooling/format-only-the-paths-you-edited
enforced_by: []
status: draft
---

## Rule

- Define once, in a module the tools import, which files each linter and formatter covers. The linter
  config, the commit hook's filter for staged files and the format scripts all read that definition.
- Where two runners must perform the same steps (the hosted CI workflow and the local "run what CI runs"
  command), have one call the other. If that cannot be done, put a comment in each naming the other, so
  a change to one is seen as owing a change to the other.

## Why

When the hook, the editor and CI each keep their own list of folders, they drift apart. Then a file
passes the hook and fails CI, or CI stops checking a folder nobody noticed was missing. One definition
means a new folder or exclusion is added once and every entry point agrees.

## Seen in practice

In one project, the commit hook formatted only the app folder while CI checked the whole repo, so every
hand-written markdown table became a red CI run plus a cleanup diff; nine files blocked a release one
day. The fix runs the formatter on staged files across the repo, and the push hook checks every changed
file, as CI does.

The source keeps its JavaScript lint and format scope in one config module. The ESLint config, the
pre-commit filter scripts and the format commands import it. Its CI lint job is a copy of the style
and security steps in the Rails local-CI file, and says so in a comment. It is kept in step by hand.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/php/coding-style.md#L26)
- [kentcdodds/kcd-skills](../../../research/93--kentcdodds--kcd-skills--2026-12-23.md)
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu/SKILL.md#L136) (part)
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/setup-ts-deep-modules/SKILL.md#L62) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: config/javascript_lint_scope.mjs
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: ESLint + Prettier, Scope
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .github/workflows/test.yml
  locator: lint-security job, header comment
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: markdown-tables entry, hook gap trigger
  origin: unknown
  backed_by: incident
  date: 2026-10-04
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: app/.husky/pre-commit
  locator: comment and lint-staged call
  origin: unknown
  backed_by: stated
```

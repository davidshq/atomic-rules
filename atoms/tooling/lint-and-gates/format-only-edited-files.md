---
number: 364
id: tooling/format-only-edited-files
title: Format only the paths you edited
kind: rule
summary: Run the formatter on the files you changed, never the whole repo unless asked; a whole-tree format rewrites unrelated files and buries the change.
scope: universal
applies_to: []
tags: [formatting, diffs, churn]
params: {}
requires: []
conflicts: []
related:
  - writing/smallest-diff-no-churn
  - git/separate-reformat-commit
  - tooling/one-definition-of-checks
enforced_by: []
status: draft
---

## Rule

- Format only the paths you edited in this turn, with a command that takes paths (`prettier --write
  <paths>`, or the project's scoped script).
- Do not run the whole-tree format command unless the user asked for a whole-repo format.
- Check that a script really scopes before trusting it: some "format" scripts run on `.` first and then on
  the paths you pass.

## Why

A whole-tree format rewrites files the change never touched, and the real change is lost in the churn. A
script that looks scoped may not be.

## Seen in practice

Agents repeatedly ran the whole-repo format after small documentation edits, rewriting unrelated markdown
tables into churn. The trap was worse because `format -- <paths>` looked scoped and still formatted
everything.

## Further reading

- [Prettier CLI](https://prettier.io/docs/cli): takes files, folders or patterns; `prettier . --write`
  rewrites everything.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/CONTRIBUTING.md#L133): "don't reformat code unrelated to your change"
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/AGENTS.md#L50): "do not reformat unrelated modules"
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/nodejs-core/rules/build-and-test-workflow.md#L146) (part), in a guide to Node.js core:
  "It only formats the diff, not the entire codebase."

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/markdown-tables.mdc
  locator: second paragraph
  origin: unknown
  backed_by: incident
  date: 2026-08-25
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/project-overview.mdc
  locator: Prettier bullet
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: markdown-tables entry, whole-repo format trigger
  origin: unknown
  backed_by: incident
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/rules/prettier-eslint.mdc
  locator: After editing
  origin: unknown
  backed_by: stated
```

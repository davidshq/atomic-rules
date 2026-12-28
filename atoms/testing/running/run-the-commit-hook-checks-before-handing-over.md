---
number: 330
id: testing/run-the-commit-hook-checks-before-handing-over
title: Run the commit hook's checks yourself before handing over
kind: rule
summary: Before finishing, run the pre-commit hook's linters and format checks over the whole tree, not only on the files you changed.
scope: universal
applies_to: []
tags: [lint, formatting, handover]
params:
  lint_commands: the project's lint and format-check commands
requires: []
conflicts: []
related:
  - tooling/versioned-pre-commit-hook
  - code/style-from-config-then-guidelines-then-code
  - testing/three-tiers-of-checks
  - tooling/one-definition-of-checks
enforced_by:
  - tooling/versioned-pre-commit-hook
status: draft
---

## Rule

Before finishing a change, run the checks the pre-commit hook runs, across the tree: {{lint_commands}}.
Fix what your change caused, and what they report in the files you changed. Tell the user about older
problems in other files, and leave those as they are.

The hook sees only staged files, and a change can leave files it did not touch failing: an export
removed while another file still imports it, a change to what the linter covers. So run the full
commands over the whole lint scope once before finishing, not only on the changed files.

## Why

When the user commits the work and the hook rejects it, the user has to stop and come back to the agent,
or fix the formatting by hand. The checks take seconds for the agent to run before handing over.

## Variants

The source runs ESLint and a Prettier check for JavaScript, Stylelint for CSS and RuboCop for Ruby, all
inside the dev container.

## Notes

Added in review (2026-12-27), not in the sources: which of the reported problems to fix.

## Further reading

- [Git: hooks](https://git-scm.com/docs/githooks): when the pre-commit hook runs, and how it can be skipped.

## In other rule sets

- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu/SKILL.md#L151): "then `nr ci` and make sure it passes"
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/nodejs-core/rules/contributing.md#L130), in a guide to Node.js core: "Run `make lint` before every commit"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/howto-land-a-fix-in-someone-elses-repo.md#L27) (part): "Run every guard their CI runs, on your final commit."
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/CONTRIBUTING.md#L44) (part):
  "Run all of them from the repository root before you open a pull request"
- [palkan/layered-rails-skills](https://github.com/palkan/layered-rails-skills/blob/8fb4b26b674dc01612d582f0328bc6cf9bb0ce85/CLAUDE.md#L39) (part): "Run before committing changes to any plugin file"

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code Style, Agent checklist, Modern JS bullets two and three
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Formatting conventions, ESLint paragraph ("run the full lint command before finishing")
  origin: unknown
  backed_by: stated
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: CLAUDE.md
  locator: Code Quality, first bullet
  origin: unknown
  backed_by: stated
```

---
number: 400
id: tooling/versioned-pre-commit-hook-installed-by-setup
title: A versioned pre-commit hook, installed by the setup script
kind: guard
summary: Keep the pre-commit hook in the repo, have it lint only staged files by type, and have the setup scripts install it so every checkout runs it.
scope: universal
applies_to: []
tags: [lint, hooks, pre-commit]
params: {}
requires: []
conflicts: []
related:
  - testing/run-the-commit-hook-checks-before-handing-over
  - code/style-from-config-then-guidelines-then-code
enforced_by: []
status: draft
---

## Check

A git pre-commit hook, kept in the repo (for example `.githooks/pre-commit`), lists the staged files
(`git diff --cached --name-only --diff-filter=ACMR`), sorts them by type, and runs each type's linter
and formatter check only on those files. A failure blocks the commit.

- The `R` in the filter matters: without it, a file that was renamed and edited is skipped. A linter
  that reads the file on disk also sees unstaged changes; to judge exactly what is committed, set those
  aside first, as `pre-commit` and `lint-staged` do.
- The project's setup scripts install the hook (point `core.hooksPath` at the folder), so a fresh
  checkout gets it without a separate step.
- Each linter runs where the project's tools are: the hook prefers the running dev container when
  there is one.
- The same checks can be offered through the `pre-commit` framework for those who use it, calling the
  same scripts.

## Why

A hook in `.git/hooks` is not versioned, so each developer's differs and new ones have none. Linting
only staged files keeps the hook fast enough that nobody turns it off.

## Variants

Another source has its setup script copy the hook into place, so the agent runs that script again
whenever it changes the hook.

## Notes

The source's hook runs RuboCop on Ruby, ESLint and Prettier on JavaScript and TypeScript, and Stylelint
on CSS. A hook does not stop an agent that never commits;
`testing/run-the-commit-hook-checks-before-handing-over` has the agent run the same checks itself.

Corrected in review (2026-12-23): the source's filter was `ACM`, which left out a renamed and edited
file in a test.

## Further reading

- [githooks](https://git-scm.com/docs/githooks): `core.hooksPath` moves the hooks out of `.git/hooks`.
- [pre-commit](https://pre-commit.com/): stashes unstaged changes while the hooks run, because checking
  them gives wrong results in both directions.
- [lint-staged](https://github.com/lint-staged/lint-staged): its default filter is `ACMR`.

## In other rule sets

- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/AGENTS.md#L82)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/git-workflow-and-versioning/SKILL.md#L237) (part)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/git-workflow/SKILL.md#L654) (part)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/CONTRIBUTING.md#L144) (part)
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/linting-neostandard-eslint9/rules/ci-and-editor-integration.md#L21) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .githooks/pre-commit
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .pre-commit-config.yaml
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Pre-commit hooks
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: bin/install-git-hooks
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/project-conventions.mdc
  locator: '"When git commit hooks or associated scripts are updated"'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: DEVELOPER.md
  locator: 8. Git Pre-commit Hook
  origin: unknown
  backed_by: stated
```

---
number: 386
id: tooling/run-the-installed-tool-not-a-bare-npx
title: Run the installed tool, not a bare npx
kind: rule
summary: Run a project's tools through its scripts; a bare `npx tsc` fetches a package from the registry when the local one is missing, and it may be another one.
scope: stack
applies_to: [npm]
tags: [dependencies, supply-chain]
params: {}
requires: []
conflicts: []
related:
  - tooling/use-the-projects-package-manager
  - tooling/one-definition-of-what-gets-checked
enforced_by: []
status: draft
---

## Rule

Call the type checker, the linter and similar tools through the scripts in `package.json`, which use
the versions in `node_modules`. If there is no script for it, call `./node_modules/.bin/<tool>`,
which fails when the tool is not installed. In a hook or in CI, never use a form that can download
something.

## Why

When the tool is not installed, `npx` takes the command's name for a package name and offers to
download that package. The compiler's command is `tsc`, but its package is `typescript`; the package
named `tsc` is another one, which only prints a notice and fails. The check also begins to depend on
the network.

## Seen in practice

A commit hook that ran its tool through `npx` failed whenever the connection to the registry
dropped.

## Notes

The direct path was added in extraction. `npx --no-install` is no substitute: it still ran the
package `tsc` from its own cache in a test.

## Further reading

- [npx](https://docs.npmjs.com/cli/v11/commands/npx): a package missing from the project is installed
  into npm's cache and run from there.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/vue-review.md#L13)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/CODE_STYLE.md
  locator: Pre-commit hook (Husky)
  origin: unknown
  backed_by: incident
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/ONBOARDING.md
  locator: Code Quality Checks
  origin: unknown
  backed_by: stated
```

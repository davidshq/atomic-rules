---
number: 325
id: testing/reinstall-locked-dependencies-before-reporting-a-blocker
title: Reinstall locked dependencies before reporting a blocker
kind: rule
summary: If tests cannot start because a native dependency is missing, reinstall from the lockfile in the existing environment and retry before reporting.
scope: universal
applies_to: []
tags: [dependencies, environment, native-modules]
params:
  reinstall: the command that restores dependencies from the lockfile
requires: []
conflicts: []
related:
  - testing/environment-failure-is-not-a-product-failure
  - tooling/use-the-projects-package-manager
enforced_by: []
status: draft
---

## Rule

When the test runner cannot start because a platform-specific native dependency is missing (a binary
built for another OS or CPU), restore the locked dependencies in the existing environment with
`{{reinstall}}`, then rerun the checks. Report a blocker only if they still cannot start.

Do not update dependencies or change the lockfile to fix it.

## Why

This usually happens when the dependency folder was installed on the host and is shared into a
container, or the reverse. Reinstalling from the lockfile is a known, safe fix; reporting it as a
blocker hands the user a one-command job.

## Variants

The source uses `yarn install --frozen-lockfile --check-files` inside the running dev container.

## Notes

This is a narrow, named remedy. A project that also adopts
`testing/environment-failure-is-not-a-product-failure` can hold both: this repair is
tried first, and only then does the failure count as the environment's.

## Further reading

- [npm ci](https://docs.npmjs.com/cli/v11/commands/npm-ci): it removes the installed packages, installs from the
  lockfile, and never writes to it.

## In other rule sets

- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-test.md#L247) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Tests, JavaScript, second bullet
  origin: unknown
  backed_by: stated
```

---
number: 522
id: tooling/install-scripts-stay-off
title: Install packages without running their scripts
kind: rule
summary: Install npm packages with their install scripts off, allow a script only for a package that needs it, and review a lockfile change like code.
scope: stack
applies_to: [nodejs]
tags: [security, dependencies, lockfiles]
params: {}
requires: []
conflicts: []
related:
  - tooling/use-the-projects-package-manager
  - tooling/no-bare-npx
  - tooling/scheduled-dependency-audit
enforced_by: []
status: draft
---

## Rule

- Install packages with their install scripts off, on this machine and in CI: for example
  `npm ci --ignore-scripts`, or the project's own setting for it. Look up how the package manager's
  installed version handles scripts, because the defaults differ between versions.
- When a package does not work without its script, say which one, read what the script does, and ask before
  you allow it. Allow that package only, in the project's configuration, never all of them.
- With npm, `--ignore-scripts` skips the project's own `prepare` and `postinstall` as well. If the project
  needs them, run them by name after the install.
- Review a change to the lockfile like code: every new or changed package in it follows from a change that
  was asked for. Leave out a lockfile change that you cannot explain, and tell the user.

## Why

An install script runs on the machine with the user's rights as soon as the package is installed, before
anyone has read it. One compromised package, even a dependency of a dependency, is then enough to take
secrets. Few packages need such a script.

## Further reading

- [npm config: ignore-scripts](https://docs.npmjs.com/cli/v11/using-npm/config): npm then runs no scripts from
  `package.json`, except one that is called by name, such as `npm test`.

## Sources

```yaml
- repo: earendil-works/pi
  commit: 2792f4750026
  path: AGENTS.md
  locator: Dependency and Install Security
  origin: unknown
  backed_by: stated
- repo: addyosmani/agent-skills
  commit: 702dac3bb228
  path: references/security-checklist.md
  locator: the table of package-manager policies
  origin: unknown
  backed_by: stated
- repo: antfu/skills
  commit: 33347c73b122
  path: skills/antfu-repo-security/SKILL.md
  locator: Package-manager hardening
  origin: unknown
  backed_by: stated
```

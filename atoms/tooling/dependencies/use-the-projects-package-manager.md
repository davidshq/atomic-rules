---
number: 398
id: tooling/use-the-projects-package-manager
title: Use the project's package manager, and only that one
kind: rule
summary: Install, add and run packages with the package manager the project's lockfile belongs to; never another one for the same ecosystem.
scope: universal
applies_to: []
tags: [dependencies, lockfiles]
params:
  package_manager: the project's package manager
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Use {{package_manager}} for package management: installing, adding, removing and running packages.
Do not use another package manager for the same ecosystem, even for a one-off command. When
dependencies need restoring, install from the lockfile without changing it.

## Why

Each package manager writes its own lockfile and resolves versions its own way. Running a second one
creates a second lockfile or rewrites the first, and the project's builds stop being reproducible.

## Seen in practice

The rule was added in a commit whose message scolds the agent for using npm in a yarn project.

## Further reading

- [Corepack](https://nodejs.org/api/corepack.html): `packageManager` in `package.json` names the one the
  project uses.
- [npm ci](https://docs.npmjs.com/cli/v11/commands/npm-ci): installs from the lockfile and never writes
  to it.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: JavaScript, second bullet
  origin: user
  backed_by: incident
  date: 2025-07-07
- repo: davidshq/dev-principles
  commit: 59987ac99317
  path: python/development-environment.md
  locator: first bullet
  origin: user
  backed_by: stated
- repo: o19s/hello-ltr
  commit: 39365b384377
  path: .cursorrules
  locator: '"Always use uv"; "DO NOT uses pyenv"'
  origin: user
  backed_by: stated
```

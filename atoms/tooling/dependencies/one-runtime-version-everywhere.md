---
number: 375
id: tooling/one-runtime-version-everywhere
title: One runtime version everywhere
kind: rule
summary: Use the one supported version of the language runtime, and change every place that selects it together - version files, images, CI and type definitions.
scope: universal
applies_to: []
tags: [versioning, ci, dependencies]
params:
  runtime: the runtime and its supported version
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Use {{runtime}} everywhere. When that version changes, change every place that selects or assumes it
in the same change: version-manager files, container images, CI configuration, package engine fields
and the runtime's type definitions. Search for the old version number before calling it done.

The same goes for a pinned command-line tool: pin it on every machine and in CI, and upgrade all of them
together.

## Why

When the version selectors disagree, code passes on one machine and fails on another, and nobody can
say which result is the real one. A partial upgrade is the usual cause.

## Seen in practice

A project pinned its database CLI on the host, in the agent VM and in CI separately. A version split
between them was one of the two failures its last upgrade caused, and it now upgrades all three together.

## Variants

The source pins Node.js 26.x and lists version selectors, Docker images, CI and Node type definitions.
Its dependency-update checklist does the same for Ruby: the version file, the Gemfile, both CI
configurations and the development and production Dockerfiles, changed together.

## Further reading

- [Dev/prod parity](https://12factor.net/dev-prod-parity): keep development, staging and production as
  similar as possible.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/docs/launch-readiness-checklist.md#L90)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/capy-install.md#L340) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: JavaScript, first bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: How to update Quepid's dependencies, step 1 (the files that pin the Ruby version)
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: supabase-cli-2116-upgrade entry
  origin: unknown
  backed_by: incident
  date: 2026-09-01
- repo: davidshq/dev-principles
  commit: 59987ac99317
  path: python/development-environment.md
  locator: second bullet
  origin: user
  backed_by: stated
- repo: davidshq/dev-principles
  commit: 59987ac99317
  path: typescript/development-environment.md
  locator: first two bullets
  origin: user
  backed_by: stated
```

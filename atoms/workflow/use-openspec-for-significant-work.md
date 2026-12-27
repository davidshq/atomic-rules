---
number: 497
id: workflow/use-openspec-for-significant-work
title: Use OpenSpec for work that needs a design
kind: rule
summary: Plan work that needs a design as an OpenSpec change; if the CLI or openspec/ folder is missing, ask before installing it, then follow what init generates.
scope: personal
applies_to: []
tags: [specs, planning, openspec]
params:
  openspec_version: 'the OpenSpec CLI version to install: latest, or the version the project pins'
requires:
  - workflow/design-docs-only-for-open-questions
conflicts: []
related:
  - meta/planning-tool-config-carries-artifact-rules
enforced_by: []
status: draft
---

## Rule

- When a change needs a design (an open question, wide reach or a new mechanism), plan it as an OpenSpec
  change in the repo: propose, then apply, then archive. Specs and changes live under `openspec/`
  and are committed with the code.
- Before proposing, check that the project is set up: an `openspec/` folder exists and `openspec --version`
  runs. If either is missing, say so and ask before installing anything. The CLI is the npm package
  `@fission-ai/openspec`, not `openspec`: `npm install -g @fission-ai/openspec@{{openspec_version}}`,
  then `openspec init` in the project root.
- Once it is set up, follow the agent instructions and commands that `openspec init` generated. Do not
  work from memory of OpenSpec's commands, which change between versions.
- Start a change with the CLI (`openspec new change`), never by creating the folder by hand. List the open
  changes first, and extend one that covers the same surface instead of opening a second.
- Proposing is planning only. Do not implement until asked to apply.

## Why

A change planned in chat leaves only a diff behind, and a reviewer has nothing to check the code against.
A proposal and design committed beside the code keep the reasons, the rejected alternatives and the
intended behavior. Pointing at what the installed version generated, instead of restating its workflow,
keeps this rule correct across OpenSpec upgrades.

## Seen in practice

The bare `openspec` name on npm is an unrelated placeholder package, so the obvious install command
installs nothing useful. One project records the correct package name next to its install step for that
reason.

## Variants

Another source sets the bar lower: every feature and every change to more than one file needs an
OpenSpec change that the user has approved. Only a one-line fix goes without.

## Notes

This atom picks a tool. It is not the rule about which work needs a design: that threshold is
`workflow/design-docs-only-for-open-questions`, required here. The workflow is advisory.
Nothing stops a feature from shipping without a change folder unless a check is added.

## Further reading

- [OpenSpec](https://github.com/Fission-AI/OpenSpec): the package name and the setup.
- [OpenSpec CLI](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md): `openspec new change` and
  `openspec list`.

## In other rule sets

- [Fission-AI/OpenSpec](../../research/77699--Fission-AI--OpenSpec--2026-12-23.md)
- [github/spec-kit](../../research/156696--github--spec-kit--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/use-openspec-for-significant-work.mdc
  locator: whole rule
  origin: user
  backed_by: incident
  date: 2026-11-02
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/use-openspec-for-significant-work-details.mdc
  locator: Flow
  origin: user
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0006-openspec-spec-driven-development.md
  locator: Decision, Consequences
  origin: unknown
  backed_by: stated
  date: 2026-06-05
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: agent-vm/lima.yaml
  locator: OpenSpec CLI provisioning step
  origin: unknown
  backed_by: incident
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/openspec.md
  locator: rule 11
  origin: user
  backed_by: stated
  date: 2026-11-02
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, first bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-27
```

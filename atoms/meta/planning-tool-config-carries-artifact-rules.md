---
number: 173
id: meta/planning-tool-config-carries-artifact-rules
title: The planning tool's config carries the rules for its artifacts
kind: pattern
summary: Put rules for proposals, designs and task lists in the planning tool's own config, so they apply when those artifacts are generated.
scope: stack
applies_to: [openspec]
tags: [planning, structure]
params: {}
requires:
  - workflow/use-openspec-for-significant-work
conflicts: []
related:
  - meta/state-each-rule-once
  - meta/generate-tool-copies-from-one-canonical-tree
enforced_by: []
status: draft
---

## Rule

When the project uses a planning tool that generates proposals, designs and task lists, put the rules
for those artifacts in the tool's own config (in OpenSpec, `openspec/config.yaml` under `rules:`, by
artifact). Keep there only rules about the artifacts themselves, each pointing at the standing rule it
serves. The standing rules stay in the rules file.

The config's project context stays short, links to the rules file and guides, and says that they win
where it disagrees with them.

The planning tool's generated command and skill files are never hand-edited: an edit there looks durable
and is discarded on the next tool upgrade. Customizations go in the config (artifact rules, operation
guidance, project context) or in the project's own rules. If a generated file looks wrong, fix its
durable home, not the copy.

## Why

The tool reads its config at the moment it writes the artifact, when a rule buried in the root rules
file is least likely to be recalled. Keeping only artifact rules there avoids a second copy of the
rules.

## Variants

A second source's rules, by artifact: a proposal states which behavior changes and which stays the
same, has a Non-goals section, cites prior decisions not to do the same thing, names the affected
surfaces and configuration flags, and calls out security impact. Specs phrase each scenario as
behavior a user or operator can observe. A design names the existing files it follows and flags
renames and moves for approval. Tasks include tests for each layer, updates to manual test scenarios
and configuration examples, a final task listing the exact test and lint commands, and nothing about
staging, committing or merging.

## In other rule sets

- [Fission-AI/OpenSpec](../../research/77699--Fission-AI--OpenSpec--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: openspec/config.yaml
  locator: rules
  origin: unknown
  backed_by: stated
  date: 2026-10-16
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: context and rules
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: openspec/config.yaml
  locator: rules and operations
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/openspec-generated-files.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-08-06
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: openspec/config.yaml
  locator: rules
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: openspec/config.yaml
  locator: context and rules
  origin: unknown
  backed_by: stated
```

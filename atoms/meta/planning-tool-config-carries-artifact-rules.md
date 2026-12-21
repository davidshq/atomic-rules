---
id: meta/planning-tool-config-carries-artifact-rules
title: The planning tool's config carries the rules for its artifacts
kind: pattern
summary: Put rules for proposals, designs and task lists in the planning tool's own config, so they apply when those artifacts are generated.
scope: stack
applies_to:
- openspec
tags:
- planning
- structure
requires: []
conflicts: []
related:
- meta/plans-name-standing-rules-once
enforced_by: []
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: openspec/config.yaml
  locator: rules
  origin: unknown
  backed_by: stated
  date: '2026-10-16'
---

## Rule

When the project uses a planning tool that generates proposals, designs and task lists, put the rules
for those artifacts in the tool's own config (in OpenSpec, `openspec/config.yaml` under `rules:`, by
artifact). Keep there only rules about the artifacts themselves, each pointing at the standing rule it
serves. The standing rules stay in the rules file.

## Why

The tool reads its config at the moment it writes the artifact, when a rule buried in the root rules
file is least likely to be recalled. Keeping only artifact rules there avoids a second copy of the
rules.

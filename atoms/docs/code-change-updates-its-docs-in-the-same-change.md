---
number: 116
id: docs/code-change-updates-its-docs-in-the-same-change
title: A code change updates the reference documentation in the same change
kind: rule
summary: A change that alters what the reference says edits the hand-written page in the same change; a staleness check cannot find wrong prose.
scope: universal
applies_to: []
tags: [documentation, reference]
params: {}
requires: []
conflicts: []
related:
  - testing/map-scenarios-to-code
enforced_by: []
status: draft
---

## Rule

A code change updates the reference documentation in the same change. This holds for a direct change,
a planned change and a bug fix alike.

- When the change alters what the reference says, edit the hand-written page for it.
- Then regenerate the generated parts and run the documentation check.
- The check finds stale generated blocks and missing sources. It does not find prose that the change
  made wrong. So read the page of each thing the change touches.
- A planned change's task list names the pages it edits.
- This covers more than reference pages. When a change adds, removes or alters something users can do,
  update the manual test scenarios too: add one for a new feature, remove or mark obsolete the one for a
  removed feature, revise steps and expected results for changed behavior. When configuration changes,
  update the example configuration file.
- Derived artifacts follow the same rule. A schema change regenerates the schema annotations in the
  models and any diagram drawn from the schema, in the same change.
- A change to a public table, view or endpoint also updates the integrator inventory, the document
  that says which tier of promise each object carries. A schema index says what exists; the
  inventory says what is promised.

## Why

Documentation left for later is not written, and a passing "docs are up to date" check gives false
comfort: it compares generated text, not meaning.

## Seen in practice

The rule first asked for the page only in direct changes, and had to be widened to planned changes and
bug fixes.

## Further reading

- [Documentation Best Practices](https://google.github.io/styleguide/docguide/best_practices.html): Google
  changes the documentation together with the code.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.opencode/commands/update-docs.md#L67):
  "Documentation should be updated alongside code changes, not as an afterthought."
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/plugin-dev/skills/command-development/references/documentation-patterns.md#L696), in a guide to writing commands:
  "Update docs when code changes"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/AGENTS.md#L83):
  "Update substantive docs like `README.md` when the plugin behavior, inventory, or usage changes."
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/CONTRIBUTING.md#L55): "if your changes affect user-facing features."
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/.github/PULL_REQUEST_TEMPLATE/enhancement.md#L72):
  "changeset fragment that does not also touch at least one file under `docs/`."

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 16
  origin: user
  backed_by: stated
  date: 2026-11-14
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Manual testing tracker, "Feature parity, not just staleness"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: rules.tasks, second and third rules
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Modifying the database
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/stable-api-surface-inventory.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-08-25
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/manual-testing-docs.mdc
  locator: first paragraph
  origin: unknown
  backed_by: stated
  date: 2026-07-09
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/documentation-standards.mdc
  locator: Documentation Maintenance, opening
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/documentation-maintenance.mdc
  locator: Local paths
  origin: unknown
  backed_by: stated
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: CLAUDE.md
  locator: Core API Changes
  origin: unknown
  backed_by: stated
```

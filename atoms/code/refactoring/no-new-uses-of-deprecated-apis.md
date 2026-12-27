---
number: 58
id: code/no-new-uses-of-deprecated-apis
title: No new uses of deprecated APIs
kind: rule
summary: Never introduce or extend an API marked deprecated; use the documented replacement.
scope: universal
applies_to: []
tags: [apis, deprecation, maintenance]
params: {}
requires: []
conflicts: []
related:
  - code/follow-an-existing-pattern-and-name-it
  - code/no-drip-conversions
enforced_by: []
status: draft
---

## Rule

- Do not introduce or extend an API that the types or the documentation mark deprecated. Use the
  documented replacement, and match code in the same package that has already migrated.
- Do not revive functions or endpoints the project has removed.
- Leave existing uses alone unless the line is one you are changing anyway; migrating the rest is its
  own change.

## Why

Deprecated APIs often still compile and run, so nothing fails and the old form spreads by copying.

## Seen in practice

Legacy form-event types in a UI framework still typechecked after their replacement arrived, so only a
rule caught new uses of them.

## Variants

A second source also replaces a deprecated use wherever it comes across one, if the fix is simple,
and records it for later if it is not. It enforces the ban on two deprecated event types with a lint
rule whose message names the replacement.

Another source applies it to test frameworks: new tests are written only in the current framework,
never in the legacy one, although its old tests still run.

## Notes

Added in review (2026-12-21), not in the source: the last bullet, which leaves existing uses alone.

## Further reading

- [no-deprecated](https://typescript-eslint.io/rules/no-deprecated/): a lint rule that reports each use
  of code marked `@deprecated`.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/deprecation-and-migration/SKILL.md#L229)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-compound/references/agents/best-practices-researcher.md#L50) (part)
- [twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill/blob/f2920b63995263f57b3e198674e89a602efba6d2/swiftui-pro/SKILL.md#L112) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/no-deprecated-apis.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-06-27
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/react-19-event-types.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-08-13
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/ai-standards.mdc
  locator: Deprecated APIs
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: eslint.config.js
  locator: no-restricted-syntax, FormEvent and FormEventHandler
  origin: unknown
  backed_by: stated
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: CLAUDE.md
  locator: Testing Conventions, "Selenium is legacy"
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: .cursorrules
  locator: sixth bullet
  origin: unknown
  backed_by: stated
```

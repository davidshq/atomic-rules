---
number: 72
id: code/read-settings-through-one-module
title: Read settings through one module
kind: rule
summary: Only the config module reads environment variables, and it parses and validates them at startup; a new one is also added to the example file.
scope: universal
applies_to: []
tags: [configuration, environment, validation, fail-fast]
params:
  config_module: the path of the config module
requires: []
conflicts: []
related:
  - docs/code-change-updates-its-docs-in-the-same-change
enforced_by: []
status: draft
---

## Rule

Read environment variables only in `{{config_module}}`. It parses each one to its type, sets the
default, and checks at startup that the required ones are there and in range. All other code takes
its values from that module, or as a parameter.

When you add a setting, add it to the config module, with a comment that gives its type, its default and
what it does. In the same change, add it to the example environment file, or to the page that documents
the settings, with its default and a one-line description. Settings that change while the program runs
are kept apart from the config module.

## Why

Environment variables read all over the code each bring their own default and their own parsing, so
two places can disagree about the same setting. A missing one fails when that line runs, not at
startup. The next person finds an undocumented one as a failure to start, or as a default they did not
know they were using.

## Variants

In a frontend that is bundled, only public values may be read at all: anything the bundler exposes
ends up in the browser.

## Notes

Merged in review (2026-12-26): `docs/document-each-new-environment-variable` was folded into this
atom.

## Further reading

- [The twelve-factor app, config](https://12factor.net/config): why settings belong in environment
  variables; this atom adds where to read them.

## In other rule sets

- [mcollina/skills](../../../research/2005--mcollina--skills--2026-12-23.md)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/security-reviewer.md#L89) (part)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/plugin-dev/skills/mcp-integration/SKILL.md#L188) (part)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/tips/repo-docs-for-agents.md#L38) (part)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/runtime-validation/references/rule.md#L118) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/configuration.mdc
  locator: Configuration Structure; Direct Environment Variable Access; Configuration Validation
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/security-standards.mdc
  locator: Environment variables and client bundles, third bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/supabase-standards.mdc
  locator: Client Configuration, Environment variables
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0010-configuration-schema-validation.md
  locator: Decision
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0006-configuration-management.md
  locator: Decision
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/configuration.mdc
  locator: Adding New Configuration
  origin: unknown
  backed_by: stated
```

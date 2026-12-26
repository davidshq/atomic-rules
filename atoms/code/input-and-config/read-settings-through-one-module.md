---
number: 72
id: code/read-settings-through-one-module
title: Read settings through one module
kind: rule
summary: Only the config module reads environment variables; it parses, defaults and validates them at startup, and everything else takes its values from there.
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

When you add a setting, add it to the config module and to the example environment file in the same
change, with its type, default and meaning. Settings that change while the program runs are kept
apart from it.

## Why

Environment variables read all over the code each bring their own default and their own parsing, so
two places can disagree about the same setting. A missing one fails when that line runs, not at
startup.

## Variants

In a frontend that is bundled, only public values may be read at all: anything the bundler exposes
ends up in the browser.

## Further reading

- [The twelve-factor app, config](https://12factor.net/config): why settings belong in environment
  variables; this atom adds where to read them.

## In other rule sets

- [mcollina/skills](../../../research/2005--mcollina--skills--2026-12-23.md)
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
```

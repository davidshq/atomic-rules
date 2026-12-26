---
number: 447
id: web/plugins-use-the-hosts-style-variables
title: Plugins use the host's style variables
kind: rule
summary: In a plugin, take colors and spacing from the host's CSS variables and put styles in classes with your own prefix, not inline.
scope: stack
applies_to: [css, plugins]
tags: [css, themes]
params: {}
requires: []
conflicts: []
related:
  - web/design-tokens-not-literals
enforced_by: []
status: draft
---

## Rule

- Take colors, borders and spacing from the variables the host application offers. Write no colors
  of your own.
- Put the styles in the plugin's stylesheet, under class names that start with the plugin's name.
  Set no styles from code, except values that are calculated.

## Why

The host's variables follow its themes, so the plugin fits in light, dark and those the user
installs. A user can override a class; an inline style wins over nearly everything. A prefix keeps
your styles out of the host and out of other plugins.

## In other rule sets

- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/mcp-server-dev/skills/build-mcp-app/references/iframe-sandbox.md#L155) (part)

## Sources

```yaml
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/css-styling-best-practices.md
  locator: Core Principles; Naming Conventions
  origin: unknown
  backed_by: stated
```

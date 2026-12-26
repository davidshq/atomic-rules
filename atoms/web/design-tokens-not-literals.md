---
number: 422
id: web/design-tokens-not-literals
title: Use the design's variables and utilities, not literal values
kind: rule
summary: No color literals in views, scripts or new CSS; use the project's CSS variables and spacing utilities, and ask before adding a new color.
scope: stack
applies_to: [web]
tags: [css, design-system, colors]
params:
  color_vars: the CSS variables that hold the project's colors
  spacing: the project's spacing utilities
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
  - web/undefined-css-variables-fail-the-check
enforced_by: []
status: draft
---

## Rule

- No color literals (`#3a7`, `rgb(...)`, named colors) in views, JavaScript or new CSS. Use
  {{color_vars}}.
- Spacing uses {{spacing}}, not one-off margins and paddings.
- Ask before adding a new color to the palette.

Before changing UI, read the nearest design-system page and pick one layer (token, semantic class,
utility or helper). Copy the nearest existing component rather than inventing a parallel color table
or a new primitive. Mockups take their palette from the same tokens.

## Why

Literal values look right on the screen where they were added and drift from the design everywhere
else; a theme or contrast fix then has to hunt them down one by one.

## Variants

The source uses its own `--q-*` variables on one surface and Bootstrap's `--bs-*` variables elsewhere,
and Bootstrap 5 spacing utilities.

## Further reading

- [Design Token-Based UI Architecture](https://martinfowler.com/articles/design-token-based-ui-architecture.html):
  design tokens as the one source of truth, and how to order them in layers.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: section 10 (server-rendered views first), third bullet
  origin: user
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code Style, "Prefer BS5 spacing utilities over one-off margins"
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/design-system.mdc
  locator: Before changing UI paragraph
  origin: unknown
  backed_by: stated
  date: 2026-06-23
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TAILWIND_BEST_PRACTICES.md
  locator: Use Semantic Design Tokens
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: docs/DESIGN_REVIEW.md
  locator: 2. Raw utility colors are overused across the app
  origin: unknown
  backed_by: stated
```

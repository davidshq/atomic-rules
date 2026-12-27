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

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/frontend-ui-engineering/SKILL.md#L176)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/flutter-dart-code-review/SKILL.md#L69)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-for-manufacturing/shared/artifact-style.md#L57)
- [Nutlope/hallmark](../../../research/72350--Nutlope--hallmark--2026-12-23.md)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/audit.native.md#L36)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/css-custom-properties/SKILL.md#L15)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/design-review/sections/outside-voices.md#L42) (part)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/AGENTS.md#L33) (part)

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

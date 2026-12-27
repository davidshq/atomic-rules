---
number: 462
id: web/write-tailwind-class-names-in-full
title: Write Tailwind class names in full
kind: rule
summary: Never assemble a class name from parts, such as `text-${size}`; choose between complete names, because the build keeps only names it finds in the source.
scope: stack
applies_to: [tailwind]
tags: [css, silent-failures]
params: {}
requires: []
conflicts: []
related:
  - web/design-tokens-not-literals
  - tooling/derive-the-allowlist-from-the-artifact
enforced_by: []
status: draft
---

## Rule

Write every utility class as a complete string in the source. Where a class depends on a value, use
a map from the value to complete names: `{ sm: "text-sm", lg: "text-lg" }[size]`. Never build a name
with a template literal or by concatenation.

## Why

The build scans the source text for class names and generates only those it finds. A name put
together at run time is never generated, so the style is missing, without an error. It may even work
in one place because some other file has the full name.

## Further reading

- [Tailwind: Detecting classes in source files](https://tailwindcss.com/docs/detecting-classes-in-source-files):
  source files are read as plain text, so a composed name is not found.

## In other rule sets

- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/skills/ui-styling/SKILL.md#L247)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/tailwind-standards.mdc
  locator: Avoid Dynamic Classes
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TAILWIND_BEST_PRACTICES.md
  locator: Never Build Class Names with Template Literals
  origin: unknown
  backed_by: stated
```

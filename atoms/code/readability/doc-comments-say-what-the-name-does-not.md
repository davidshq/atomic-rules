---
number: 36
id: code/doc-comments-say-what-the-name-does-not
title: A doc comment says what the name does not
kind: rule
summary: A documentation comment adds units, edge cases, failure conditions or the reason; leave out one that repeats the name, and sections that would be empty.
scope: universal
applies_to: []
tags: [comments, documentation]
params: {}
requires: []
conflicts: []
related:
  - code/kiss
  - python/docstrings-on-everything
enforced_by: []
status: draft
---

## Rule

A documentation comment tells the reader something the name and the signature do not: the form of a
value, its units, when the function fails, why it works this way.

- Do not write "Returns the name" on a function called `name`. Write "Returns the variable name
  including any type suffix, such as `count%`".
- The first line is a complete short summary, because indexes and tooltips show only that.
- Leave out sections with nothing in them, such as an arguments section for a function without
  arguments.
- For each error a function or type can produce, say what causes it and what the caller can do about
  it.
- When you change the function, check that its comment still holds.

## Why

A comment that repeats the name costs a line and a reader's attention, and it hides the comments
that do say something. What a caller cannot get from the signature is mostly how it fails.

## Variants

The first source is written in Rust and uses the language's customary headings: `# Errors` on every
function that returns a `Result`, `# Panics` where it can panic, and `# Safety` on every `unsafe`
function.

## Further reading

- [Rust API guidelines, documentation](https://rust-lang.github.io/api-guidelines/documentation.html):
  asks for the error, panic and safety conditions of each function.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/documentation-and-adrs/SKILL.md#L21)
- [anthropics/claude-plugins-official](../../../research/50509--anthropics--claude-plugins-official--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: Documentation, Best Practices, items 1, 4 and 6; Documentation Requirements by Item Type
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .cursor/rules/qb64fresh-rust-docs.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/documenting-knowledge.mdc
  locator: last two bullets
  origin: unknown
  backed_by: stated
```

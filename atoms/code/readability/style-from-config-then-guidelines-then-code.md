---
number: 89
id: code/style-from-config-then-guidelines-then-code
title: Style configs first, then written guidelines, then the code
kind: rule
summary: Take style from the file's linter and formatter config, then the design system and written guidelines, and the code last; raise better code as a question.
scope: universal
applies_to: []
tags: [lint, formatting, style, design-system, guidelines]
params: {}
requires: []
conflicts: []
related:
  - writing/smallest-diff-no-churn
  - tooling/versioned-pre-commit-hook-installed-by-setup
  - web/design-tokens-not-literals
  - meta/human-guides-own-shared-conventions
  - code/follow-an-existing-pattern-and-name-it
enforced_by:
  - tooling/versioned-pre-commit-hook-installed-by-setup
status: draft
---

## Rule

When deciding how new code should look (formatting, naming, idiom), take the answer from the first of
these that covers it:

1. **The style config that governs the file:** the formatter and linter settings for that tree and
   language. Where a codebase has several, use the one for the file you are editing, not the one for
   the code nearest to it or the code written most recently.
2. **The written guidelines:** a design system or its tokens, a style guide, the coding conventions in
   the developer documentation.
3. **The existing code,** only where neither of the above says anything.

How recently code was written does not make it the intended style. Newer code that differs from the
config or the guidelines is not a sign that they are out of date. Do not carry habits from another part
of the codebase, or from older or newer code in the same file, into new lines. Do not reformat older
lines or unrelated sections just to make them consistent.

If the code seems to follow a better style or design than the config or the guidelines, follow the
config and the guidelines anyway, and raise it as a question: name the files that differ and the rule
they differ from. If the user agrees, the config or the guideline is changed to match, as a change of
its own.

## Why

An agent's default style is an average of everything it has seen, and in a mixed codebase it picks up
whichever style is nearest. A config or a guideline records a decision; the code records only what
happened, and a hurried change or a copied snippet can be the newest code in a tree without being what
anyone chose. Following the config keeps new code clean without a reformatting diff, and raising the
difference as a question lets the user decide which one is right.

## Notes

The source states only the first step: match the linter config for the file you touch. Its checklist
also says to write new code "to modern conventions", and gives none for its legacy tree, which leaves
open what to do there. The order of authority after the config, and raising better code as a question,
were set by the library's owner on 2026-12-21.

An adopter should write the project's style differences down where the agent reads them, especially
where two languages disagree (trailing commas required in one and forbidden in the other).

Added in review (2026-12-21), not in the source: the narrowing to how code looks, so structure is left
to `code/follow-an-existing-pattern-and-name-it`.

## In other rule sets

- [multica-ai/andrej-karpathy-skills](../../../research/242874--multica-ai--andrej-karpathy-skills--2026-12-23.md)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code Style, "Agent checklist — match the linter for the file you touch"
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/rules/prettier-eslint.mdc
  locator: opening paragraph
  origin: unknown
  backed_by: stated
```

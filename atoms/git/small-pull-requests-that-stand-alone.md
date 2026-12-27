---
number: 156
id: git/small-pull-requests-that-stand-alone
title: Small pull requests that stand alone
kind: rule
summary: Split a large change into pull requests that are each useful and correct alone, and mark one that is not finished as a draft.
scope: universal
applies_to: []
tags: [pull-requests, review]
params: {}
requires: []
conflicts: []
related:
  - code/refactors-ship-as-their-own-changes
  - writing/commit-messages-say-what-and-why
enforced_by: []
status: draft
---

## Rule

- Split a large change into steps, each of which can be merged and is of use without the next one.
- The title says what the change is for, and matches the description and the code.
- Open unfinished work as a draft, and say what you want feedback on.

## Why

A small change is reviewed sooner and more carefully. In a large one, reviewers read the first files
and skim the rest.

## Further reading

- [Google, small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html): small changes are reviewed more quickly and more thoroughly,
  and are simpler to roll back.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/CLAUDE.md#L52)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/CONTRIBUTING.md#L250)
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/CONTRIBUTING.md#L93)
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/docs/CONTRIBUTING_PROFILES.md#L91)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/CONTRIBUTING.md#L174)
- [shanraisshan/claude-code-best-practice](../../research/75431--shanraisshan--claude-code-best-practice--2026-12-23.md)
- [simonwillison/agentic-engineering-patterns](../../research/simonwillison--agentic-engineering-patterns--2026-12-23.md)
- [t3dotgg/tstack](../../research/5397--t3dotgg--tstack--2026-12-23.md)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/pr.md#L184) (part)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/CONTRIBUTING.md#L102) (part)
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/CONTRIBUTING.md#L10) (part)

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Best practices for pull request
  origin: unknown
  backed_by: stated
```

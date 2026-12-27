---
number: 251
id: sourcing/check-maintenance-before-adding-a-dependency
title: Check that a dependency is maintained before adding it
kind: rule
summary: Before adding or recommending a package, look up its last release, its activity and its use; prefer the platform's own API, and write down any exception.
scope: universal
applies_to: []
tags: [dependencies, maintenance, third-party]
params:
  stale_after: how long without a release counts as stale
requires: []
conflicts: []
related:
  - sourcing/check-outside-facts-in-their-source
  - tooling/scheduled-dependency-audit
enforced_by: []
status: draft
---

## Rule

Before adding or recommending a package:

- check that the package exists and is the one you mean, from its page and its source repo. Models make
  up package names, and an attacker can register such a name or one that looks almost right;
- check whether the language or the platform already does it (`fetch` in current Node, for example);
- look up when it was last released and whether issues are answered (`npm view <package> time`, the
  project's page). No release for {{stale_after}} calls for a closer look, and an abandoned package
  is not added;
- be wary of a brand-new package with no track record, and of one that hardly anyone uses;
- a small, finished library may rightly have few releases. If you choose an old one, write down why.

Look these up now. Do not rely on what you remember about the package.

## Why

A model recommends the packages that were popular in its training data, some of which have since
been abandoned or replaced by a built-in. An unmaintained dependency gets no security fixes and
blocks later upgrades.

## Variants

The source looks closer after 2 years without a release, and treats 5 years or more as abandoned.

## Notes

Added here, not in the source: looking it up instead of relying on memory, and (2026-12-23) the check
of the name.

## Further reading

- [Evaluating Open Source Software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software):
  a short checklist; unmaintained software is likely to be insecure. It looks for a release within 12 months.
- [We Have a Package for You!](https://arxiv.org/abs/2406.10279): a study of package names made up by
  code-generating models.

## In other rule sets

- [steipete/agent-scripts](../../research/7740--steipete--agent-scripts--2026-12-23.md)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md#L294) (part)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/laravel-plugin-discovery/SKILL.md#L16) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/dependency-selection-standards.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Fetch - Native fetch vs node-fetch; timeout via AbortController
  origin: unknown
  backed_by: stated
```

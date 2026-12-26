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

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Best practices for pull request
  origin: unknown
  backed_by: stated
```

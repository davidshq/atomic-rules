---
id: code/a-number-shows-where-it-comes-from
title: A number shows where it comes from
kind: rule
summary: Do not leave a number or a string whose origin a reader cannot see; give it a named constant that says what it is.
scope: universal
applies_to: []
tags: [constants, readability]
params: {}
requires: []
conflicts: []
related:
  - code/one-constant-for-values-two-layers-share
enforced_by: []
status: draft
---

## Rule

Do not leave a number or a string in the code whose origin a reader cannot see. Give it a
named constant that says what it is.

## Why

Nobody dares to change a number they cannot explain. A value that is written out in several places
is also changed in only some of them.

## Further reading

- [no-magic-numbers](https://eslint.org/docs/latest/rules/no-magic-numbers): the lint rule, with the
  values that it can be told to ignore.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid magic numbers/strings
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CODE_STANDARDS.md
  locator: Magic Numbers
  origin: unknown
  backed_by: stated
```

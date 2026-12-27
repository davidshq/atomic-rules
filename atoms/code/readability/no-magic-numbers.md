---
number: 57
id: code/no-magic-numbers
title: No magic numbers
kind: rule
summary: Do not leave a magic number or string, one whose origin a reader cannot see, in the code; give it a named constant that says what it is.
scope: universal
applies_to: []
tags: [constants, readability]
params: {}
requires: []
conflicts: []
related:
  - code/single-source-for-shared-values
enforced_by: []
status: draft
---

## Rule

Do not leave a magic number or string in the code: one whose origin a reader cannot see. Give it a
named constant that says what it is.

## Why

Nobody dares to change a number they cannot explain. A value that is written out in several places
is also changed in only some of them.

## Further reading

- [no-magic-numbers](https://eslint.org/docs/latest/rules/no-magic-numbers): the lint rule, with the
  values that it can be told to ignore.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.github/prompts/refactor.prompt.md#L36)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-code-reviewer.md#L248)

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

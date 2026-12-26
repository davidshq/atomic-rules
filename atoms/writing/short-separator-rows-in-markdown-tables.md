---
number: 504
id: writing/short-separator-rows-in-markdown-tables
title: Short separator rows in Markdown tables
kind: rule
summary: Write three dashes per column in a Markdown table's separator row, plus any alignment colons; do not pad cells or dashes to line the columns up.
scope: personal
applies_to: []
tags: [markdown, tables, diff-size]
params: {}
requires: []
conflicts: []
related:
  - writing/smallest-diff-no-churn
enforced_by: []
status: draft
---

## Rule

In a Markdown table, write each cell of the separator row as `---`, or `:---`, `---:` or `:---:` for
alignment. Do not stretch the dashes or pad cells so that the columns line up in the source. If the
project's formatter lays tables out differently, follow the formatter.

## Why

In a padded table, one longer cell changes every row, and the diff hides which cell was edited. The
rendered table looks the same.

## Notes

This is `personal`: some people read tables in the source and want them lined up. Giving way to the
formatter was added in extraction, not in the source.

## Further reading

- [GitHub Flavored Markdown](https://github.github.com/gfm/): the separator row needs only hyphens and
  optional colons, and spaces around a cell's text are dropped.

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/rules/markdown-tables.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
```

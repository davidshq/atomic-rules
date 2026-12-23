---
id: bash/quote-the-heredoc-delimiter
title: Quote the heredoc delimiter unless you want expansion
kind: rule
summary: Write `<<'EOF'` when the text must stay as it is, such as a generated script; use a plain `<<EOF` only to fill in values.
scope: stack
applies_to: [bash]
tags: [quoting, generated-scripts]
params: {}
requires: []
conflicts: []
related:
  - bash/quote-expansions-and-build-lists-in-arrays
enforced_by: []
status: draft
---

## Rule

- Text that holds `$` or backquotes meant for later, such as a script being generated, uses a quoted
  delimiter: `cat <<'EOF'`.
- Use a plain `<<EOF` only when values must be filled in now, and then escape each `$` that must
  survive.

## Why

With a plain delimiter the variables are replaced while the file is written, usually by nothing. The
generated script looks right in the source and is broken on disk.

## Further reading

- [bash(1), Here Documents](https://www.man7.org/linux/man-pages/man1/bash.1.html): if any part of the delimiter is quoted, the lines are not
  expanded.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Quote Heredoc Delimiters Appropriately'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/testing/TEST_PATTERNS.md
  locator: '22. Test Setup: Heredoc Variable Expansion'
  origin: unknown
  backed_by: stated
```

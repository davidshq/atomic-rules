---
number: 27
id: code/bound-recursion-over-user-input
title: Bound recursion over user input
kind: rule
summary: Code that follows includes, imports or nesting in a user's input detects cycles by canonical path, limits the depth, and shows the chain in the error.
scope: universal
applies_to: []
tags: [input, robustness]
params: {}
requires: []
conflicts: []
related:
  - safety/cap-the-memory-of-risky-runs
enforced_by: []
status: draft
---

## Rule

When the input decides how deep your code recurses (includes, links, nested groups):

- keep the chain of items that are open now, by canonical path, and report a cycle before reading an
  item that is already in it;
- stop at a fixed maximum depth, with an error of its own;
- also limit the total number of items or bytes. If each file includes the next one twice, 24 levels
  make 33 million reads without a cycle;
- show the whole chain in the errors, not only the last item.

## Why

A file that includes itself, or nesting made on purpose, otherwise ends in a stack overflow that
names no file.

## Variants

The source allows 64 levels.

## Notes

The source describes its cycle check as a set of all the paths visited. If a path stays in that set
after its file is done, a file that is included twice, without a cycle, is refused as well. This
atom therefore compares with the open chain only.

Added in review (2026-12-23), not in the source: the limit on the total.

## Further reading

- [CWE-674](https://cwe.mitre.org/data/definitions/674.html): uncontrolled recursion as a known
  weakness, with its effects and remedies.
- [CWE-776](https://cwe.mitre.org/data/definitions/776.html): nested definitions that grow
  exponentially, also called the billion laughs attack.

## In other rule sets

- [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/blob/ff8913ca900023b4b50b7d0db54fb9c321d7d29f/skills/security-audit/unit-review/dep-parser.md#L21)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/thrift.md#L32) (part)

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/adrs/ADR-0012-preprocessor-architecture.md
  locator: Cycle Detection; Safety Limits; Error Types
  origin: unknown
  backed_by: stated
```

---
number: 479
id: workflow/list-what-a-change-touches-first
title: List what a change touches before making it
kind: rule
summary: Before a source change, go through the known places where changes here cause side effects, check each, and name what was checked and what was not.
scope: universal
applies_to: []
tags: [side-effects, regressions]
params:
  touch_points: the places in this codebase where changes tend to have side effects
requires: []
conflicts: []
related:
  - workflow/preserve-behavior-unless-authorized
enforced_by: []
status: draft
---

## Rule

Before a source change, go through this list and check each item the change could affect:
{{touch_points}}, and the existing callers. Name in the reply what was checked and what was not.

Read the comment on a line before you remove the line.

## Why

Regressions come from the side effect nobody thought of, and in one codebase they come from the same
few places again and again. A fixed list brings those places up every time; "be careful" does not.

## Variants

The source is an editor extension. Its list: editor buffers and what runs on save (formatting,
whitespace trimming, encoding), the file watcher, the queue of git writes, reloaded state against
state in memory, and the timing of asynchronous code.

## Further reading

- [Chesterton's Fence](https://fs.blog/chestertons-fence/): do not remove a thing until you know why it
  is there.

## In other rule sets

- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/AGENTS.md#L7)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, "Before a source change, list what it touches and check each"
  origin: unknown
  backed_by: stated
  date: 2026-09-27
```

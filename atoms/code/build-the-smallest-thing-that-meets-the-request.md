---
id: code/build-the-smallest-thing-that-meets-the-request
title: Build the smallest thing that meets the request
kind: rule
summary: No new layer, injection point, cache or fallback the request does not need; prefer a fix that removes code or restores what was there to a new mechanism.
scope: universal
applies_to: []
tags: [simplicity, yagni, scope]
params: {}
requires: []
conflicts: []
related:
  - workflow/no-unrequested-hardening
  - writing/smallest-diff-no-churn
  - code/extract-on-the-second-copy
enforced_by: []
status: draft
---

## Rule

- Build the smallest thing that meets the request. Add no layer, injection point, cache or setting
  for a need that does not exist yet.
- Prefer a fix that removes code, or restores what was there, to a new mechanism.
- Do not write a safeguard or a fallback for a case that is very unlikely, that testing would catch,
  or that another safeguard already covers. When a part the program cannot work without fails to
  load, stop with an error; do not switch to a second copy of it.
- Do add a safeguard for something that can realistically happen, or that would do serious harm if
  it did.

A test for an abstraction: if it does not make the present code simpler or easier to test, it is too
early.

## Why

Code for cases that do not occur is still read, tested and kept in step with the rest. A fallback
for a broken installation is worse, because it hides the fault that should have been reported.

## Seen in practice

A project kept a second implementation of its core functions, about 290 lines, in case the first
failed to load, and logic to choose between them in more than nine files. Without the first the
program could not work anyway. All of it was removed.

## Further reading

- [Yagni](https://martinfowler.com/bliki/Yagni.html): what a feature built for a need that is only
  presumed costs, even when the guess turns out right.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, "Build the smallest thing that meets the ask"
  origin: unknown
  backed_by: stated
  date: 2026-09-27
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 28, Avoid Over-Engineering Edge Case Protections
  origin: unknown
  backed_by: incident
  date: 2026-01-18
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/code-review.md
  locator: '"Are you overarchitecting"; "We want to write good code but also pragmatic code"'
  origin: user
  backed_by: stated
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: .claude/commands/code-review.md
  locator: '"Are you overarchitecting"; "We want to write good code but also pragmatic code"'
  origin: user
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: Pragmatic Engineering
  origin: unknown
  backed_by: stated
```

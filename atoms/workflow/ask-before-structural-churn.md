---
number: 464
id: workflow/ask-before-structural-churn
title: Ask before renames, moves and broad rewrites
kind: rule
summary: Before a rename, file move or broad rewrite nobody asked for, propose it with its reason and a smaller alternative; a general "refactor" does not authorize it.
scope: universal
applies_to: []
tags: [refactoring, scope, diffs]
params: {}
requires: []
conflicts: []
related:
  - writing/smallest-diff-no-churn
  - workflow/preserve-behavior-unless-authorized
  - safety/a-yes-covers-one-action
enforced_by: []
status: draft
---

## Rule

Keep changes to what the task needs. Before a substantive rename, a file move, a broad rewrite or
other churn the user did not request, stop and ask, giving:

- the change you propose;
- why it is worth doing;
- a smaller alternative that would also serve.

A general instruction to refactor or tidy does not authorize such churn. Once the user approves a
specific change, that approval stands for that change; you need not ask again each time you touch it.
A design or plan flags any rename, move or broad rewrite as needing this approval.

## Why

Renames and moves touch many files and bury the real change in the diff. They also break the user's
habits and any open branches. The user can only weigh the cost if they see the proposal before the
work is done, with the cheaper option beside it.

## Notes

"Specific approval persists" means one approved change can be carried through many edits. It does not
extend to the next rename of the same kind, which still needs its own yes.

## Further reading

- [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html): Google keeps
  refactorings, moves and renames apart from features and fixes.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Scope and change control, fourth bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: rules.design, second rule
  origin: unknown
  backed_by: stated
```

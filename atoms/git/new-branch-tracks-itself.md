---
number: 149
id: git/new-branch-tracks-itself
title: A new branch tracks itself, never the main branch
kind: rule
summary: Create a branch so that its upstream is a branch of the same name, not the main branch.
scope: universal
applies_to: []
tags: [branches]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When you create a branch, do not let it track the main branch. Create it without tracking
(`git switch -c <name>`, or `--no-track` when branching from a remote branch), and set its upstream to
a remote branch of its own name on the first push (`git push -u origin <name>`).

## Why

Branching from `origin/main` makes it the new branch's upstream. Then `git status` reports the branch
against main instead of its own remote copy, and with `push.default=upstream` a bare `git push` pushes the
work straight to main.

## Notes

Added in review (2026-12-21), not in the source: the Why; the source gives no reason.

## Further reading

- [git switch](https://git-scm.com/docs/git-switch): `--no-track`.
- [git config](https://git-scm.com/docs/git-config): `push.default`, and `push.autoSetupRemote`, which sets the upstream on the
  first push.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/git.md
  locator: rule 12
  origin: unknown
  backed_by: stated
  date: 2026-11-07
```

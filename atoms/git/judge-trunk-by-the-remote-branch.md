---
number: 147
id: git/judge-trunk-by-the-remote-branch
title: Judge the trunk by the remote branch, not local main
kind: rule
summary: To say how far a branch is from trunk or what to rebase onto, fetch and use origin/main; local main lags because fetch never updates it.
scope: universal
applies_to: []
tags: [diagnosis]
params:
  trunk: the remote-tracking trunk branch, such as origin/main
requires: []
conflicts: []
related:
  - testing/mutation-testing-runs-incrementally
enforced_by: []
status: draft
---

## Rule

When reporting how far a branch is from trunk, whether trunk is moving, or what to rebase or merge onto:
run `git fetch` if you can, then compare against `{{trunk}}` only (in `merge-base`, `rev-list` and
baselines). Do not draw conclusions from `git branch` or the local trunk branch.

## Why

A plain fetch and editor auto-fetch update `origin/main`, not the local `main` branch, so local `main`
can be weeks behind without anyone noticing.

## Seen in practice

A review once reported trunk as frozen since July and overstated the branch's debt, from a stale local
`main`; `origin/main` was current.

## Further reading

- [git fetch](https://git-scm.com/docs/git-fetch): it updates the remote-tracking branches.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-worktree/SKILL.md#L46) (part)
- [t3dotgg/tstack](https://github.com/t3dotgg/tstack/blob/b4260d887cf22bd26617cdf86847138577d46414/skills/babysit-pr/SKILL.md#L43) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/trunk-is-origin-main.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-09-14
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: trunk-is-origin-main entry
  origin: unknown
  backed_by: incident
```

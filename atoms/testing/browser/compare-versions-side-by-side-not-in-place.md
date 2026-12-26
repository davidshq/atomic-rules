---
number: 274
id: testing/compare-versions-side-by-side-not-in-place
title: Compare versions side by side, not by switching files in place
kind: rule
summary: To compare old and new behavior, run the old version as a second instance with its own worktree and data; never swap files in the working tree.
scope: universal
applies_to: []
tags: [comparison, worktrees, screenshots]
params: {}
requires: []
conflicts: []
related:
  - testing/compare-with-the-old-version-before-calling-it-a-regression
  - safety/check-other-sessions-before-resetting-shared-state
  - git/user-owns-the-index
enforced_by: []
status: draft
---

## Rule

To see how an older version behaved, run it as a second instance: a separate git worktree checked out
at the old ref, its own server on another port, and its own copy of the data, so its writes never reach
the main database. Compare the two instances side by side.

Do not reproduce old behavior by stashing, checking out old files over the working tree, or rebuilding
in place, and do not replace test scripts to replay an old implementation. To try a proposed change,
apply it in the separate worktree, resetting it to the baseline between variants.

## Why

Switching files in place is fragile: it touches the user's working tree and index, needs a rebuild each
way, and loses track of which version is on screen. A side-by-side instance leaves the user's checkout
alone and lets the same steps run against both versions at once.

## Notes

The copy of the data keeps the newer schema, so an old version can fail on a migration the branch
added. The source accepts that risk and asks to flag it, not work around it.

## Further reading

- [Git: git worktree](https://git-scm.com/docs/git-worktree): several working trees for one repo.

## In other rule sets

- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/latency-optimization/measuring.md#L62) (part)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/.agents/skills/ce-skill-work/references/evaluate.md#L21) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/branch-ui-diff/SKILL.md
  locator: introduction and "Data"
  origin: unknown
  backed_by: incident
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/branch-ui-diff/references/comparison-gallery.md
  locator: Capture isolated comparisons, third bullet
  origin: unknown
  backed_by: stated
```

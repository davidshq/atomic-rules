---
number: 273
id: testing/compare-a-branch-with-its-base-on-screen
title: Compare a branch with its base on screen
kind: procedure
summary: Find the screens a branch affects, run the base version beside the current one, and capture the same states in both for a before and after report.
scope: stack
applies_to: [web]
tags: [screenshots, visual-regression]
params:
  baseline_command: the command that starts the old version as a second instance on its own port
requires: []
conflicts: []
related:
  - testing/compare-versions-side-by-side-not-in-place
  - testing/match-state-before-comparing-screenshots
  - testing/look-at-every-screenshot-you-cite
  - testing/keep-manual-scenarios-mapped-to-code
  - review/pr-screenshots-for-visible-changes
  - safety/check-other-sessions-before-resetting-shared-state
enforced_by: []
status: draft
---

## Steps

When the user asks what a branch changes on screen:

1. Check that the development server is up. Do not stop or restart it.
2. Take the diff from the merge base with the main branch, and list the screens and states it can
   affect. If there are none, say so and stop.
3. Leave out what was already compared against the same base and has not changed since. Tell the
   user how many are left, and ask which to capture unless they said all.
4. Start the base version with `{{baseline_command}}`: a separate worktree, its own port and its own
   copy of the data. Check first that no other session is using that instance.
5. For each screen, bring both versions to the same state, with the same user, data and window size,
   and capture every state that matters: loaded, dialog open, success, error. Name the files by
   screen and state, ending in `before` and `after`.
6. Where a step changes data, prepare the same data on both sides before you start.
7. Open every pair and look at it. Report each difference as intended or not, and name the screens
   you did not capture.

Leave the base instance running; stop it only on request.

## Why

A reviewer sees the code of a change to the interface and has to imagine the result. Pairs from the
same state show it, including the side effects on screens the author did not think of.

## Notes

Listed here as one procedure; the rules it applies are atoms of their own.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/branch-ui-diff/SKILL.md
  locator: Steps
  origin: unknown
  backed_by: stated
```

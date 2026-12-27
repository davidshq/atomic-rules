---
number: 494
id: workflow/two-fix-rounds-then-rethink
title: After two rounds of fixes, stop patching
kind: rule
summary: Allow at most two review-and-fix rounds per change; if a third still finds real bugs, stop and propose simplifying, cutting scope or reverting.
scope: universal
applies_to: []
tags: [debugging, review-rounds]
params: {}
requires: []
conflicts: []
related:
  - workflow/fix-forward-ask-before-rollback
  - workflow/undo-a-fix-that-did-not-help
enforced_by: []
status: draft
---

## Rule

Do at most two rounds of review and fix on one change. If a third round still finds real bugs, or a
fix breaks something else, stop patching. Say so, and propose a simpler design, a smaller scope or a
revert.

After two failed corrections of the same thing, recommend a fresh session that starts from a written
spec.

## Why

Bugs that keep appearing after fixes say that the design is wrong for the problem, and each patch
makes the design harder to see. A long session also fills with failed attempts that steer the next
one.

## Seen in practice

Several of the defects found in one day had been introduced by that same day's fixes.

## Variants

Another source has the agent search the web for the problem after two failed attempts, instead of
trying a third idea of its own.

## Further reading

- [Best practices](https://code.claude.com/docs/en/best-practices): after two failed corrections, a clean
  session with a better prompt works better than a third.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/astra-review.md#L98)
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-create-pr/SKILL.md#L102)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/references/debug.md#L33)
- [gsd-build/get-shit-done](../../research/64007--gsd-build--get-shit-done--2026-12-23.md)
- [obra/superpowers](../../research/342894--obra--superpowers--2026-12-23.md)
- [t3dotgg/tstack](../../research/5397--t3dotgg--tstack--2026-12-23.md)
- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail-task-to-pr/SKILL.md#L172) (part)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/.agents/skills/ce-skill-work/references/respond-to-review.md#L13) (part)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/review-policy.md#L185) (opposite): count the review rounds, and never limit them.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, "At most two review-and-fix rounds per change"
  origin: unknown
  backed_by: stated
  date: 2026-09-27
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: Lessons from the defects, "Fixes regress too"
  origin: unknown
  backed_by: incident
  date: 2026-09-20
- repo: davidshq/iforgot2
  commit: 5772a58fa856
  path: .cursor/rules/general.mdc
  locator: '"If you fail at fixing an issue 2 times"'
  origin: user
  backed_by: stated
```

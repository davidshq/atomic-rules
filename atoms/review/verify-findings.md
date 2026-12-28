---
number: 219
id: review/verify-findings
title: Verify a finding before reporting or fixing it
kind: rule
summary: 'Treat a review finding as a hypothesis: read the code around it, look for a guard that already handles it, and reproduce it before fixing it.'
scope: universal
applies_to: []
tags: [findings, false-positives]
params: {}
requires: []
conflicts: []
related:
  - sourcing/reproduce-before-asserting
  - review/findings-first-by-severity
  - testing/regression-test
enforced_by: []
status: draft
---

## Rule

A review finding, your own or another reviewer's, is a hypothesis.

- Before reporting it, read the code around it, follow the execution path and look for a guard or an
  early return that already handles the case. Report only what survives.
- Before fixing it, write a test that reproduces it. If no test can, show the bug another way, such as
  a command's output, a log or a screenshot. If you cannot show it at all, say so and do not patch.
- Drop a finding that needs a situation the user will not realistically meet, unless the spec covers
  it. This does not hold for security: an attacker brings the unlikely situation about on purpose.
- Say whether the change introduced the problem or it was there before.

## Why

Findings are often recognized by pattern, not by reading: a division looks unguarded, a race looks
possible. A false one costs an investigation, and a fix for a bug that does not exist can add a real
one.

## Seen in practice

A review recorded a possible division by zero. The code returned early on empty input and also
checked the divisor.

## Variants

One source rules out, unless the spec says otherwise, races that need two actions within
milliseconds, memory use and performance.

## Notes

Added in review (2026-12-23), not in the source: the exception for security.

Corrected in review (2026-12-26): the source says not to patch whenever no test can reproduce the
finding. That contradicted `testing/regression-test`, so other evidence now counts too.

## Further reading

- [Code Review](https://code.claude.com/docs/en/code-review): Claude's review has a separate step that
  checks each finding against the code and drops false positives.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md#L181):
  "check it against the callers, guards and tests that reach the changed code"
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/astra-review.md#L77): "Verify each one against the code before changing anything"
- [alibaba/open-code-review](../../research/60339--alibaba--open-code-review--2026-12-23.md): "Check a finding before it is reported"
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-dispatcher/SKILL.md#L87): "Verify against code first."
- [anthropics/claude-plugins-official](../../research/50509--anthropics--claude-plugins-official--2026-12-23.md): "Validate each issue before reporting it"
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/references/review-medium.md#L11):
  "Treat reviewer reports as unverified claims - verify each against the code without editing files yet."
- [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/blob/ff8913ca900023b4b50b7d0db54fb9c321d7d29f/skills/security-audit/UNIT-REVIEW.md#L279):
  "A second read-only agent checks the findings against the code before a person reads the report."
- [DietrichGebert/ponytail](../../research/218829--DietrichGebert--ponytail--2026-12-23.md): "No finding without a concrete case"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/docs/guides/ce-simplify-code.md#L126): "it re-checks each finding against the current code"
- [garrytan/gstack](../../research/145557--garrytan--gstack--2026-12-23.md): "Prove a critical finding before fixing it"
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/docs/engineering/code-review.md#L73): "Sub-agent output is a hypothesis, not evidence."
- [obra/superpowers](../../research/342894--obra--superpowers--2026-12-23.md): "Check a review comment against the code before acting on it"
- [t3dotgg/tstack](../../research/5397--t3dotgg--tstack--2026-12-23.md): "Verify what a review bot says before acting"
- [twostraws/SwiftUI-Agent-Skill](../../research/6818--twostraws--SwiftUI-Agent-Skill--2026-12-23.md) (part): "Do not invent problems"

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, "Review findings are hypotheses, not facts"
  origin: unknown
  backed_by: stated
  date: 2026-09-27
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 5, Verify Findings Before Documenting
  origin: unknown
  backed_by: incident
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/commands/pragverify.md
  locator: Process, steps 1 and 2
  origin: unknown
  backed_by: stated
```

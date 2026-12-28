---
number: 323
id: testing/record-only-what-ran
title: Record only the coverage actually run
kind: rule
summary: Mark a check as run only if you ran it; say what it covered, keep its real time, label simulated results, never call a partial pass full.
scope: universal
applies_to: []
tags: [manual-testing, reporting, honesty, evidence]
params: {}
requires: []
conflicts: []
related:
  - testing/map-scenarios-to-code
  - workflow/finish-the-batch-not-a-slice
  - testing/never-overwrite-evidence
  - workflow/prove-it-before-you-say-it
enforced_by: []
status: draft
---

## Rule

When recording the result of a check:

- Record it only for what you actually exercised. Leave other entries alone; "never run" is honest and
  useful. Never invent history to fill a gap.
- Say what was covered, what was not and what remains. Partial coverage is normal; say so, with any concrete
  blockers, rather than implying the whole scenario was verified. A check that cannot be finished leads
  its result with the cause in bold (**Blocked:** ..., **Partial:** ...), so that it is not read as "not
  reached". Keep a clean pass's note brief, and a note on a pass that found and fixed
  something as long as it needs to be.
- Record the time the check ran, not the time you wrote it down. Registering old evidence later does
  not make it new.
- During a long check, record verified checkpoints as you go, labeled as partial and naming what is
  pending, rather than leaving an older result in place until the end. Replace them with the final
  result when done.
- If a result was simulated (an intercepted response to show an error state), label it simulated and
  do not claim that what it skipped, such as saving, was tested.
- In a run log, an empty "excluded" list is a claim that nothing was excluded.
- A passing automated test does not tick a manual checklist row. Compare what the test asserts with
  what the row promises.
- Never report the result of a run you sent to the background and did not wait for: that is an exit
  code you never saw.

## Why

A tracker is trusted exactly as far as its entries are true. One entry that says "pass" for a check
that only opened a dialog, or that carries today's date for last week's run, makes every entry
suspect.

## Notes

Changed in review (2026-12-27): bullets that repeated each other were merged; no detail was dropped.

What an agent says in its replies is covered by `workflow/prove-it-before-you-say-it`.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/jira-integration/SKILL.md#L240), in a skill for Jira tickets:
  "Fill test status, pass counts and coverage only from a test run you saw in this session ..."
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-verify-change/SKILL.md#L182): "Never score a skipped check as passing."
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-fix.md#L328): "Never claim verification (passing tests, manual checks) you"
- [simonwillison/agentic-engineering-patterns](../../../research/simonwillison--agentic-engineering-patterns--2026-12-23.md): "Report only what was really run"
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/diagnosing-superpowers/prompts/quality-evidence.md#L13) (part): "find assistant text claiming done, fixed,"

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/manual-testing/SKILL.md
  locator: Recording results
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/branch-ui-diff/references/comparison-gallery.md
  locator: Capture isolated comparisons, fifth bullet; Verify and deliver
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/screenshot_review.md
  locator: Screen capture history; Completing a screenshot batch
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/living-histories.mdc
  locator: Ran and Excluded sentences
  origin: unknown
  backed_by: incident
  date: 2026-08-13
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/manual-testing-docs.mdc
  locator: third and fourth paragraphs
  origin: unknown
  backed_by: incident
  date: 2026-08-30
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: terminal-output-preference entry, foreground for DB work
  origin: unknown
  backed_by: stated
```

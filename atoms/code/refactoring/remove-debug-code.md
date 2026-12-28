---
number: 78
id: code/remove-debug-code
title: Remove debug code, do not comment it out
kind: rule
summary: Before finishing, search the diff for debug output, hard-coded log paths and commented-out code, and delete them; keep lasting debug output behind a switch.
scope: universal
applies_to: []
tags: [debugging, cleanup]
params:
  debug_switch: the setting that turns debug output on
requires: []
conflicts: []
related:
  - workflow/undo-a-fix-that-did-not-help
  - workflow/mark-code-you-are-debugging
  - safety/nothing-private-in-the-repo
enforced_by: []
status: draft
---

## Rule

Before finishing, search your changes for what debugging left behind: extra output, log files with
hard-coded paths, blocks of commented-out code. Delete it. Do not comment it out, because git keeps
the history.

Debug output that is worth keeping goes through the project's debug function, behind its switch,
`{{debug_switch}}`, and is off by default.

## Why

Leftover debug code runs in production, writes to paths that exist only on one machine, and leaves
the next reader unsure whether it is meant to be there.

## Seen in practice

Logging added by an agent, with absolute paths from the machine it ran on, was still active in
released code, between marker comments that suggested it was temporary.

## Further reading

- [no-console](https://eslint.org/docs/latest/rules/no-console): a lint rule that finds console output
  left in code for the browser.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/definition-of-done.md#L31): "No dead code, debug output, or commented-out blocks left behind"
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/clean-up-comments/references/rule.md#L3): "debug elements are removed before deploying to production."
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.github/prompts/refactor.prompt.md#L19) (part): "Commented-out code blocks (delete, don't leave as comments)"
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/elm.md#L33) (part), in a review guide for Elm:
  "left in code paths that ship to production"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-simplify-code/references/personas/comment-reviewer.md#L16) (part): "or is commented-out code, delete it."

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 4, Remove Debug Code, Don't Just Comment It
  origin: unknown
  backed_by: incident
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Do not comment out code
  origin: unknown
  backed_by: stated
```

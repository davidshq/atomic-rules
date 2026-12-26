---
number: 210
id: review/check-the-whole-codebase-and-its-direction
title: Review the whole codebase and its direction
kind: procedure
summary: On request, review the entire codebase for real problems, compare the documents with reality, and write one dated, prioritized report.
scope: universal
applies_to: []
tags: [codebase-review, technical-debt]
params:
  report_folder: where review reports are kept
requires: []
conflicts: []
related:
  - review/findings-first-by-severity
  - review/a-review-request-means-report-and-stop
  - docs/keep-a-not-doing-list
  - review/keep-a-list-of-accepted-risks
enforced_by: []
status: draft
---

## Steps

When the user asks for a review of the whole codebase, not of a change:

1. Read the documents that state the design, the plan and the current phase, then the structure of
   the code.
2. Compare the two. List where the code does not follow the stated design, and where a document no
   longer matches the code.
3. Read the code for bugs, security problems, missing error handling, duplication, dead code,
   critical paths without tests, and parts that are more complicated than the product needs.
4. Leave out risks the user has already accepted. Name the list they are on, so that the user can
   check it.
5. Write one report, `{{report_folder}}/<date>_codebase-review.md`: a summary, then the findings by
   priority, each with a file and line, what breaks if it is not fixed, and a short suggested fix.
6. For each finding, add how likely it is to matter in practice. A finding can be correct and still
   not be worth doing.

If the codebase is healthy, say so. Do not make up issues to fill the report.

## Why

Reviews of single changes never see what builds up between them: documents that fell behind, a
design nobody follows any more, two copies of one helper. An open-ended review also invites padding,
so it needs a stated way to say that nothing is wrong.

## Variants

Two sources also have the agent update the strategic documents during the review. A third has it
review as five roles, among them an expert in the platform and an experienced tester, and give each
item both a general and a pragmatic priority.

## In other rule sets

- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail-audit/SKILL.md#L11)
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/improve-codebase-architecture/SKILL.md#L3) (part)

## Sources

```yaml
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: .claude/commands/codebase-review.md
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .claude/commands/codebase-review.md
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/codebase-review.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/ACCEPTABLE_RISKS.md
  locator: opening, "Purpose"
  origin: unknown
  backed_by: stated
```

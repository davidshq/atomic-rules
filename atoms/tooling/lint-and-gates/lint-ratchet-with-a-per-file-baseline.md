---
number: 368
id: tooling/lint-ratchet-with-a-per-file-baseline
title: Ratchet a new convention with a per-file baseline
kind: guard
summary: A lint rule allows each file its recorded count of an old pattern and fails on any more; new files get zero, and the baseline only goes down.
scope: universal
applies_to: []
tags: [lint, legacy, conventions]
params:
  baseline_file: the checked-in file that records each file's allowed count
requires: []
conflicts: []
related:
  - tooling/encode-a-house-convention-as-a-lint-rule
  - code/every-exception-carries-its-reason
  - testing/never-weaken-a-check-to-make-it-pass
enforced_by: []
status: draft
---

## Check

When a convention is adopted in a codebase that already breaks it in many places, a lint rule counts
the occurrences of the old pattern in each file and compares the count with `{{baseline_file}}`:

- A file may keep up to its recorded count; every occurrence past it is an error.
- A file not in the baseline, including every new file, has an allowance of zero.
- Whoever removes an old occurrence lowers that file's count in the same change.
- Raising a count needs a stated reason, reviewed with the change.

## Why

A rule that fails on every old occurrence either never gets turned on or gets a blanket exclusion, and
then it stops new code from doing nothing. A count per file lets the rule go on today: the old code
stays as it is, nothing new is added, and the count can only fall.

## Seen in practice

The source counts two patterns in its frontend controllers, direct listeners on `document` and
assignments to `innerHTML`, and records the allowance in a JSON file keyed by controller path. The
rule's message names the replacement to use: framework-managed actions, or server-rendered markup with
targets.

## Notes

Be plain about what a count cannot see. It stops growth, but it does not notice an old occurrence
replaced by a different one in the same file, and a pattern match misses aliases and computed names.
The source writes these limits down beside the rule, so nobody takes a green lint run for more than it
proves.

## Further reading

- [Bulk suppressions](https://eslint.org/docs/latest/use/suppressions): ESLint can do this itself;
  `--suppress-all` records the existing violations, and new ones are still reported.

## In other rule sets

- [addyosmani/agent-skills](../../../research/126488--addyosmani--agent-skills--2026-12-23.md)
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/software-factory/EXAMPLE-TASKS.md#L44)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: scripts/eslint/stimulus_conventions.mjs
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Stimulus conventions, closing paragraph
  origin: unknown
  backed_by: stated
```

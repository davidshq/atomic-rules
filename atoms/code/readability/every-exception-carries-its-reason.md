---
number: 39
id: code/every-exception-carries-its-reason
title: Every exception to a convention carries its reason
kind: rule
summary: Disabling a lint rule, opting out of a convention or raising an allowance needs a written reason beside it; a rule you disagree with is changed, not dodged.
scope: universal
applies_to: []
tags: [lint, conventions, review]
params: {}
requires: []
conflicts: []
related:
  - testing/never-weaken-a-check-to-make-it-pass
  - tooling/lint-ratchet-with-a-per-file-baseline
  - code/fix-the-fault-not-the-mechanism
  - tooling/forward-only-gate-from-a-watermark
enforced_by: []
status: draft
---

## Rule

- A lint rule turned off in the config gets a comment saying why.
- A one-off suppression says why on the same line, in the form the tool supports (for example
  `eslint-disable-next-line <rule> -- <reason>`).
- A new opt-out from a project convention names the concrete case that needs it: a lifecycle the
  convention cannot handle, or a response it cannot produce. "It was easier" is not a reason.
- Raising a recorded allowance, such as a lint baseline or a coverage exclusion, states its reason in
  the change, where the reviewer sees it.
- If you disagree with a rule itself, propose changing the config for everyone. Do not disable it
  again and again, one place at a time.
- When you write a custom check that allows exceptions, take each exception as an annotation beside
  the code it excuses, in a fixed form that requires a reason (for example
  `-- <check>: skip <reason>`). Do not take a list of exceptions in a separate file, far from the code.

## Why

A suppression without a reason cannot be reviewed, and later nobody can tell whether it is still
needed, so it is never removed. A stated reason lets a reviewer accept or refuse it, and lets someone
remove it once the case is gone. A coding agent asked to make a check pass will reach for a
suppression unless it has to justify one.

## Notes

Added in review (2026-12-21), not in the source: the last sentence of the last bullet, against a
separate list of exceptions.

## Further reading

- [Configure rules](https://eslint.org/docs/latest/use/configure/rules): how to write the reason into a
  suppression, and how to have unused ones reported.

## In other rule sets

- [addyosmani/agent-skills](../../../research/126488--addyosmani--agent-skills--2026-12-23.md)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/flutter-dart-code-review/SKILL.md#L396)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/matlab.md#L53)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/pregate.md#L2587)
- [Nutlope/hallmark](../../../research/72350--Nutlope--hallmark--2026-12-23.md)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Formatting conventions, "Spec rule sets" paragraph
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Turbo navigation, last bullet; Stimulus conventions, closing paragraph
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .github/CONTRIBUTING.md
  locator: Making Changes, rubocop sub-bullets
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: scripts/check-security-definer-hygiene.mjs
  locator: escape annotations in header
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: scripts/check-new-table-grants.mjs
  locator: escape hatch in header
  origin: unknown
  backed_by: stated
```

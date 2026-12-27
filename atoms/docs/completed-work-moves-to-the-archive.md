---
number: 117
id: docs/completed-work-moves-to-the-archive
title: What is completed moves to the archive when it is completed
kind: rule
summary: Finished work moves to an archive once the live document says what it decided; only what is open or still in use stays live.
scope: universal
applies_to: []
tags: [archive, documentation, todo]
params:
  archive: 'where completed and superseded documents go: a folder, or a single file with a section per document'
requires: []
conflicts: []
related:
  - docs/append-only-histories-are-never-rewritten
  - docs/keep-a-not-doing-list
enforced_by: []
status: draft
---

## Rule

When something is completed, move it to the archive, {{archive}}, then.

- **What moves:** a step or phase that is done, a finished to-do item, an answered question, a finished
  review's findings and its record of what was built, a measurement that only served a step now done.
- **What stays:** a step not done, a question not answered, a rule that new work still follows, a
  reference that describes the code as it is now.
- A plan counts as completed only once its acceptance criteria pass; do not archive it before.
- Before an answered question or a finished step moves, write what it decided into the part of the live
  document it shapes: the design, the plan, the order of steps. A line that only says "answered, moved to
  the archive" is not enough.
- A document that is all completed moves whole, and its file is deleted. When only part is completed,
  that part moves, under the same headings, and each names the other at its top.
- A to-do file holds only what is still to do. Do not leave a finished item in the list with a tick. When
  part of an item is built, that part moves. What later work needs (how it works now, a rule to follow)
  goes into the permanent document it belongs to, and the item points there.
- Keep only what is still valuable: what was wrong, why, and what was done, with its commit. Cut text
  that only repeats another record.

## Why

Only what is relevant should be in view. A live folder where finished plans sit beside open ones makes
every reader, and every agent, sort them again. But archiving a discussion takes its conclusion with it,
so a live document that does not state the conclusion points readers at a place they should not need to
open. A to-do list that keeps its done items makes the reader find the open ones among them each time.

## Seen in practice

Two answered questions of a design study were moved to the archive, leaving only a line that said so. The
study no longer said which of two mechanisms had been chosen or in which order two features came.

## Variants

The source uses one archive file per repo, with each finished document as a section of it, because a
file per finished document multiplied the files.

A second source moves each finished to-do item to an archive file beside the to-do list and checks
for leftovers at the end of a session.

Other sources remove a finished to-do item outright, and take the commit as its record.

## Notes

Merged in review (2026-12-22): `docs/live-text-says-the-answer-before-archiving` was folded into this
atom.

Merged in review (2026-12-26): `docs/todo-files-hold-only-open-work` was folded into this
atom.

## Further reading

- [Documentation Best Practices](https://google.github.io/styleguide/docguide/best_practices.html): argues
  for going further and deleting dead documents.

## In other rule sets

- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/docs/workflows.md#L378)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/prp-implement.md#L376) (part)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/review/TODOS-format.md#L58) (part)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/cleanup.md#L3) (part)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/skills/brand/references/asset-organization.md#L128) (part)
- [snarktank/ai-dev-tasks](../../research/7796--snarktank--ai-dev-tasks--2026-12-23.md) (opposite): ticks off
  each task in the list as it is done.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/documents.md
  locator: rule 7, "What is completed moves to the archive when it is completed"
  origin: user
  backed_by: stated
  date: 2026-11-13
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Documentation, second bullet, "Archive completed plans only after their acceptance criteria pass"
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/documents.md
  locator: rule 7, "An answer moves only after the live text says it"
  origin: user
  backed_by: incident
  date: 2026-12-09
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: TODO and Completed Item Maintenance
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/documents.md
  locator: rule 7, "The files in docs\todo\ hold what is still to do, not what is done"
  origin: user
  backed_by: stated
  date: 2026-12-18
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Documentation, second bullet, "Remove an entry when it is done"
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Writing in the repo, "todo.md holds open items only"
  origin: unknown
  backed_by: stated
  date: 2026-09-23
```

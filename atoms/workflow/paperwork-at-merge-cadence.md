---
number: 483
id: workflow/paperwork-at-merge-cadence
title: Paperwork goes at the merge, not at each change
kind: rule
summary: Reviews, status rewrites and questions about kept behaviors are done once per merge; open questions wait on a silent list.
scope: repo
applies_to: []
tags: [documentation, cadence]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

The paperwork around a change is done once per merge into the main branch, not per change: reviews,
and the edits of the status file beyond its "next" and known bugs. At the end of a change, do not ask
the user to rule on each judgment call that followed the existing behavior. Add each as a row to a
"to review" list, which stays silent until the user asks for it or the merge comes.

A measured fact goes into the recorded output or test that shows it, with one line saying what it
shows. It does not go into a running document of findings.

## Why

When every change ends with rulings to ask for, the user spends more time answering than the change
took. And a findings document that every change appends to grows past the length anyone reads.

## Seen in practice

Every change ended with a list of rulings to request, and one section of findings had grown to about
3,000 lines that no session read whole.

## Notes

Changed in review (2026-12-24): the scope is now `repo`, because it rests on the source
repo's status file and "to review" list.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/documents.md
  locator: rule 7, "The paperwork around a change goes at the merge cadence"
  origin: user
  backed_by: incident
  date: 2026-10-18
```

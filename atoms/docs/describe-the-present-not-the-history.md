---
number: 118
id: docs/describe-the-present-not-the-history
title: A document describes things as they are now
kind: rule
summary: When a fact changes, rewrite the sentence that states it; do not leave the old text and append "since then" or "as of" notes.
scope: universal
applies_to: []
tags: [documentation, updates]
params:
  archive: 'where completed and superseded documents go: a folder, or a single file with a section per document'
requires: []
conflicts: []
related:
  - writing/smallest-diff-no-churn
  - docs/completed-work-moves-to-the-archive
  - docs/append-only-histories-are-never-rewritten
enforced_by: []
status: draft
---

## Rule

A document describes things as they are now. When a fact changes, rewrite the sentence or row that states
it so that it says what is true today. Do not leave the old text and add "since then", "as of <date>",
"built since", "update:" or "done, as of" beside it. What is no longer true or no longer open moves to
the archive, {{archive}}, not into a history paragraph.

Dates are fine where they help: when something was measured, built or decided. Where the history is
the subject, give it a table or a section of its own, never prose scattered through the text.

## Why

Appending is the cheap edit, so it is what an agent does by default. After a few rounds the reader
must replay the whole sequence to learn the present state, and the next agent copies the style.

## Seen in practice

A dozen design studies were brought up to date by adding "since then" and "as of <date>" notes through
the prose, instead of correcting the prose and archiving what was done.

## Further reading

- [Timeless documentation](https://developers.google.com/style/timeless-documentation): avoid words that
  tie a text to a point in time.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/documents.md
  locator: rule 7, "A document describes things as they are now; updates are worked in, not appended"
  origin: user
  backed_by: incident
  date: 2026-12-09
- repo: davidshq/garden
  commit: 1aa574318178
  path: content/health/nutrition/AGENTS.md
  locator: '"Do not add dated review or evidence sections"'
  origin: unknown
  backed_by: stated
  date: 2026-12-09
```

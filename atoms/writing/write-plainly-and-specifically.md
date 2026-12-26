---
number: 507
id: writing/write-plainly-and-specifically
title: Write plainly and specifically
kind: rule
summary: 'Short sentences with one idea each, the point first and references after it, and the specifics kept: names, counts, exact messages.'
scope: universal
applies_to: []
tags: [style, documentation, replies]
params: {}
requires: []
conflicts: []
related:
  - writing/commit-messages-say-what-and-why
  - writing/smallest-diff-no-churn
enforced_by: []
status: draft
---

## Rule

Write plainly and specifically. The reader is technical but may not have the context.

- Use short sentences with one idea each. About 25 words is a rule of thumb, not a limit.
- Say what happened or what is meant first. Put references (a decision's id, a section number) after
  it, never in place of it.
- Keep the specifics: file names, line numbers, counts, exact messages. Plain means clear, not
  general. "18 programs where the error is reported at the wrong line" beats both "some exceptions"
  and "18 rows (D5)".
- Use normal word order and common words. Avoid chains of parentheses and semicolons.
- Name the thing. Where several projects have an upstream, never write "upstream" alone.

This covers new text: documents, comments, commit messages and replies.

## Why

Dense documents breed dense documents: each session copies the style it reads. The rule asks for
specifics so that plain writing does not turn vague; clarity and precision go together.

## Further reading

- [Writing for a global audience](https://developers.google.com/style/translation): simple words and short
  sentences.
- [Top 10 tips](https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice): lead with what
  matters most.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/writing.md
  locator: rule 10
  origin: user
  backed_by: incident
  date: 2026-11-02
```

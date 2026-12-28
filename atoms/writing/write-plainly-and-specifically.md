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

## In other rule sets

- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-security/agents/finding-explainer.md#L23), for an agent that explains findings:
  "Short, plain sentences: one idea each, 20 words at most."
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/model-migration.md#L2528), in a guide to changing models:
  "Write for an intelligent but low-context reader."
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/_STYLE_GUIDE.md#L13): "Prefer concrete, familiar words and short sentences."
- [JuliusBrussee/caveman](../../research/128438--JuliusBrussee--caveman--2026-12-23.md): "One idea per sentence, short words, answer first"
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/perfect-docs/style.md#L3): "short sentences, one idea each, stated as fact"
- [Leonxlnx/taste-skill](../../research/132901--Leonxlnx--taste-skill--2026-12-23.md) (part): "Plain words, no slogans"
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/plain-language/references/rule.md#L47) (part): "Short sentences (15-20 words)"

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

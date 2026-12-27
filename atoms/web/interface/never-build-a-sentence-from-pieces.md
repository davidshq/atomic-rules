---
number: 436
id: web/never-build-a-sentence-from-pieces
title: Never build a sentence from translated pieces
kind: rule
summary: Translate a whole sentence as one message with named placeholders and plural forms; never join fragments or add an "s" in code.
scope: stack
applies_to: [web, i18n]
tags: [translation, copy]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

- One sentence is one message. Put values in as named placeholders.
- Keep sentences that refer to each other in the same message.
- Use the plural forms of the message format, such as `{count, plural, one {# file} other {#
  files}}`. Do not choose between singular and plural in code.

## Why

Joined fragments fix the word order of one language, and a translator who sees only "is" or "of"
cannot translate it. Many languages have more than two plural forms.

## Further reading

- [W3C: composite messages](https://www.w3.org/International/articles/composite-messages/): what goes wrong when
  a message is put together from parts.
- [ICU: Formatting Messages](https://unicode-org.github.io/icu/userguide/format_parse/messages/): plural forms
  in the message itself.

## In other rule sets

- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/clarify.md#L71)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/translation-strings/SKILL.md#L38)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/pot.md#L23) (part)

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: packages/osd-i18n/GUIDELINE.md
  locator: Splitting; Text with plurals
  origin: unknown
  backed_by: stated
```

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
related:
  - code/no-translation-catalog-before-a-second-language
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

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: packages/osd-i18n/GUIDELINE.md
  locator: Splitting; Text with plurals
  origin: unknown
  backed_by: stated
```

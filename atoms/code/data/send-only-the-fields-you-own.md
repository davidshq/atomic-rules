---
number: 84
id: code/send-only-the-fields-you-own
title: Send only the fields you own
kind: rule
summary: When you update a record in another system, send just the changed fields your program is responsible for; never send empty values for the rest.
scope: universal
applies_to: []
tags: [api, sync, data-loss]
params: {}
requires: []
conflicts: []
related:
  - code/outside-ids-are-a-cache-not-an-identity
  - code/a-missing-record-is-not-a-delete
enforced_by: []
status: draft
---

## Rule

Decide which fields of the outside record your program owns. An update sends only those of them that
have changed. Leave all other fields out completely; do not send them as an empty list or an empty
text. Test with a record in which every other field is filled in.

## Why

Many services take an empty value as "clear this". A sync that sends the whole record then deletes
the tags and notes the user added there.

## Notes

The test was added in extraction.

## Further reading

- [RFC 7396](https://www.rfc-editor.org/rfc/rfc7396): JSON merge patch; a field that is left out stays,
  and one sent as null is removed.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.kiro/agents/django-reviewer.md#L65) (part)
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/add-community-extension.md#L332) (part)

## Sources

```yaml
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: docs/raindrop-api-best-practices.md
  locator: Edge-owned writes only (field-selective)
  origin: unknown
  backed_by: stated
```

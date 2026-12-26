---
number: 434
id: web/list-state-survives-the-detail-page
title: A list keeps its state when the user comes back from a detail page
kind: rule
summary: Carry the list's filters, sort and page in the link to a detail page, so Back restores them; accept only a return address inside the app.
scope: stack
applies_to: [web]
tags: [navigation, urls, security]
params: {}
requires: []
conflicts: []
related:
  - react/server-state-stays-out-of-the-ui-store
enforced_by: []
status: draft
---

## Rule

When a list has filters, a sort or a page, a user who opens an item and goes back finds the list as
they left it. Keep that state in the URL, and hand it to the detail page, for example in a
`returnTo` parameter that its Back link uses.

Check `returnTo` before using it: resolve it with `new URL(returnTo, location.origin)`, and accept it
only if the result's `origin` is the app's own. Then go to the resolved `href`, not to the text you were
given. If the router needs a path, also refuse one that starts with `//`. If `returnTo` is missing,
cannot be parsed or fails the check, go to the plain list.

## Why

Someone working through a list loses their place at every item when Back resets it. The check
matters because browsers read an address that starts with `//` as another site, so an unchecked
parameter lets a crafted link send users elsewhere. Looking at the first characters is not enough,
because the browser drops tabs and line breaks before it reads the address.

## Seen in practice

A review page kept its filters in the URL, but the Back link on the detail page went to the bare
list, so users started over after every item.

## Notes

Added in review (2026-12-23): comparing origins.

## Further reading

- [OWASP: Unvalidated Redirects and Forwards](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html):
  what an unchecked return address allows.

## In other rule sets

- [Leonxlnx/taste-skill](../../../research/132901--Leonxlnx--taste-skill--2026-12-23.md)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/design-review/SKILL.md#L563) (part)
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/skills/hallmark/references/flow.md#L60) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Dashboard - Preserve list state when navigating to detail and back
  origin: unknown
  backed_by: incident
```

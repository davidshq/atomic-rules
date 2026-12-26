---
number: 418
id: web/check-a-response-before-parsing-it-as-json
title: Check a response before parsing it as JSON
kind: rule
summary: Look at the status and content type before calling `json()`; error responses from middleware are often plain text or an HTML login page.
scope: stack
applies_to: [web]
tags: [apis, errors]
params: {}
requires: []
conflicts: []
related:
  - web/only-the-data-layer-calls-the-backend
enforced_by: []
status: draft
---

## Rule

Do not call `response.json()` before you have checked the response. If the status is not a success,
read the body as text, parse it as JSON only if the content type says that it is, and show a message
that fits the status. Put this in the shared request helper, so that no caller has to remember it.

Watch for a redirect to a login page as well: the request then succeeds, with HTML.

## Why

Authentication and CSRF middleware answer before the API code runs, and often in plain text. Parsing
that as JSON throws a syntax error, which hides the real one: the user is not allowed to do this, or
is signed out.

## Seen in practice

A user without the right role pressed a button and got "Unexpected token F in JSON", because the
server had answered "Forbidden". On another page of the same app, a redirect after the session had
expired put the login form into the middle of the dashboard.

## Further reading

- [MDN: Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch): the
  examples check `response.ok` before they call `response.json()`.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/json-safety/references/rule.md#L114)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/scientific-db-pubmed-database/SKILL.md#L167) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Dashboard - fetch() + res.json() fails when auth returns plain text
  origin: unknown
  backed_by: incident
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Dashboard - htmx + 302 redirect embeds login in fragments
  origin: unknown
  backed_by: incident
```

---
number: 316
id: testing/offer-a-signed-in-view-of-the-change
title: Offer the user a signed-in view of the change
kind: rule
summary: After a visible change, offer to open the exact page in the user's own browser, already signed in; never a bare URL or a headless agent browser.
scope: stack
applies_to: [web]
tags: [review, browser, handover]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-ui-changes-with-screenshots
  - workflow/leave-the-dev-server-running
enforced_by: []
status: draft
---

## Rule

- When you finish a change the user can see, ask in the wrap-up whether to open it for review, naming the
  page.
- On yes, make sure the dev server is up, then open that exact view in the user's own browser, already
  signed in as a test user, with a helper script.
- Do not hand over a bare URL, and do not "open" it in your browser automation, which the user
  cannot see.

## Why

A link the user opens lands on the sign-in screen when the session does not travel with it. The helper
mints a test user's session and puts it in the link, so it works on whatever port the tab lands on.

## Seen in practice

Four attempts to show a change (the agent's headless browser, a bare URL, a sign-in link, and opening
the URL through the editor) each left the user on the sign-in screen or the organization picker,
because a forwarded port carried no session. The user then asked to be offered a signed-in review after
every change.

## In other rule sets

- [gsd-build/get-shit-done](../../../research/64007--gsd-build--get-shit-done--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/offer-browser-review.mdc
  locator: whole rule
  origin: user
  backed_by: incident
  date: 2026-11-01
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: offer-browser-review entry
  origin: user
  backed_by: incident
  date: 2026-11-01
```

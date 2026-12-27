---
number: 313
id: testing/no-snapshots-of-live-responses
title: Test outside services and websites on saved copies, not live
kind: rule
summary: Test against saved copies of outside responses and web pages; never snapshot a live response, and check it only against a schema.
scope: universal
applies_to: []
tags: [third-party, fixtures, apis, browser, network]
params: {}
requires: []
conflicts: []
related:
  - testing/live-api-tests-are-scheduled-and-do-not-block
  - testing/unit-tests-run-with-the-network-off
enforced_by: []
status: draft
---

## Rule

Do not write snapshot tests against live responses of an outside service. Test the parsing on
recorded fixtures, and check a live response only against its schema: the fields and types your code
needs.

When a test needs a page from a website you do not control, save a copy of the page and have the test open
it from a local address. Do not load the live site in the test.

Remove account data and other personal content from a saved response or page before it goes into the repo.
Write down where it came from and when, and save it again when the response's format or the page's
structure changes.

## Why

Live data changes daily for reasons that have nothing to do with your code. Each diff is noise, so
people learn to accept the new snapshot unread, and the one diff that mattered goes in with the
rest. A live site also asks for a login, limits requests or is down, and each of these fails a test although
the code is right.

## Notes

A saved copy cannot show that the original has changed.
`testing/live-api-tests-are-scheduled-and-do-not-block` covers a separate check for that. Removing personal
content and writing down the origin were added in extraction.

Merged in review (2026-12-26): `testing/test-against-a-saved-copy-of-a-website` was folded into this
atom.

## Further reading

- [Playwright: best practices](https://playwright.dev/docs/best-practices): test only what you control, not
  outside servers.
- [Playwright: mocking with HAR files](https://playwright.dev/docs/mock): recording a page's requests and
  replaying them in a test.

## Sources

```yaml
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .cursor/rules/testing.mdc
  locator: Coverage and scope, last bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/chatgpt-better
  commit: a4327bf3a35e
  path: .cursorrules
  locator: '"If tests involve hitting an actual website"'
  origin: user
  backed_by: stated
```

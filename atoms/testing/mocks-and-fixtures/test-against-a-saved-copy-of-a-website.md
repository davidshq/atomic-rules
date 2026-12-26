---
number: 339
id: testing/test-against-a-saved-copy-of-a-website
title: Test against a saved copy of a website
kind: rule
summary: When a test needs a real web page, save a copy of the page and serve it from a local address; do not load the live site.
scope: universal
applies_to: []
tags: [fixtures, browser, network]
params: {}
requires: []
conflicts: []
related:
  - testing/live-api-tests-are-scheduled-and-do-not-block
  - testing/no-snapshots-of-live-responses
  - testing/unit-tests-run-with-the-network-off
enforced_by: []
status: draft
---

## Rule

When a test needs a page from a website you do not control, save a copy of the page and have the
test open it from a local address. Do not load the live site in the test.

Remove account data and other personal content from the copy before it goes into the repo. Write
down where the page came from and when, and save it again when the site changes.

## Why

A live site changes, asks for a login, limits requests or is down, and each of these fails a test
although the code is right. A saved page gives the same result every time.

## Notes

A saved copy cannot show that the site has changed.
`testing/live-api-tests-are-scheduled-and-do-not-block` covers a separate check for that. The second
paragraph of the rule was added in extraction.

## Further reading

- [Playwright: mocking with HAR files](https://playwright.dev/docs/mock): recording a page's requests and
  replaying them in a test.

## Sources

```yaml
- repo: davidshq/chatgpt-better
  commit: a4327bf3a35e
  path: .cursorrules
  locator: '"If tests involve hitting an actual website"'
  origin: user
  backed_by: stated
```

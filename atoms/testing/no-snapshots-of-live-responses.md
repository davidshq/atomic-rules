---
number: 313
id: testing/no-snapshots-of-live-responses
title: No snapshot tests of live API responses
kind: rule
summary: Do not snapshot responses from a service you do not control; test the parser on fixtures and check live responses against a schema.
scope: universal
applies_to: []
tags: [third-party, fixtures, apis]
params: {}
requires: []
conflicts: []
related:
  - testing/live-api-tests-are-scheduled-and-do-not-block
enforced_by: []
status: draft
---

## Rule

Do not write snapshot tests against live responses of an outside service. Test the parsing on
recorded fixtures, and check a live response only against its schema: the fields and types your code
needs.

## Why

Live data changes daily for reasons that have nothing to do with your code. Each diff is noise, so
people learn to accept the new snapshot unread, and the one diff that mattered goes in with the
rest.

## Further reading

- [Playwright: best practices](https://playwright.dev/docs/best-practices): test only what you control, not
  outside servers.

## Sources

```yaml
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .cursor/rules/testing.mdc
  locator: Coverage and scope, last bullet
  origin: unknown
  backed_by: stated
```

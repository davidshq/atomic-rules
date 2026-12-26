---
number: 303
id: testing/mock-the-host-api-in-one-setup-file
title: Mock the host API in one setup file
kind: rule
summary: Mock the whole host API your code uses (`chrome.*`, an editor's API) in one shared setup file, and reset it before each test.
scope: stack
applies_to: [browser-extension, plugins]
tags: [mocks, isolation]
params: {}
requires: []
conflicts: []
related:
  - testing/mocks-match-the-real-shape
  - testing/mocks-return-a-fresh-object-per-call
enforced_by: []
status: draft
---

## Rule

Code that runs inside a browser or an editor calls an API that does not exist in unit tests. Mock it
in one setup file that every test loads, with all the parts the code uses. Reset the mocks and their
stored data before each test. A test then changes only the part it is about.

## Why

Mocks written test by test each cover a different part and differ in small ways. Data that one test
saved in a mocked storage is still there for the next.

## Sources

```yaml
- repo: davidshq/chatgpt-better
  commit: a4327bf3a35e
  path: TESTING_BEST_PRACTICES.md
  locator: 'Key Setup File Requirements; Pitfall 3: State Pollution Between Tests'
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/CHROME_EXTENSION_TESTING_BEST_PRACTICES.md
  locator: Chrome API Mocking
  origin: unknown
  backed_by: stated
```

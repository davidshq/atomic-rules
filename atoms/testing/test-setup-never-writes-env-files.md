---
number: 346
id: testing/test-setup-never-writes-env-files
title: Test setup never writes environment files
kind: rule
summary: Pass test settings to the server process as environment variables; never copy a test env file over the one development uses.
scope: universal
applies_to: []
tags: [environment, e2e, dev-environment]
params: {}
requires: []
conflicts: []
related:
  - testing/set-and-verify-the-test-environment-before-fixtures
enforced_by: []
status: draft
---

## Rule

Test setup passes its settings to the processes it starts, through their environment. It never
creates, copies or overwrites an environment file such as `.env.local`, even if it means to restore
it afterwards.

## Why

A file left behind by a test run changes every later start of the development server without a
message, and a run that is interrupted never reaches its cleanup.

## Seen in practice

A browser-test config copied its env file into place before starting the dev server. The copy stayed
after the run, and from then on the development server talked to a different backend, with nothing
to show it.

## Variants

The source loads the test file in the test config and hands the values over in Playwright's
`webServer.env`. Vite prefers them to the values in its own env files.

## Further reading

- [Vite: env variables](https://vite.dev/guide/env-and-mode): a variable that is already set wins over the env
  files.
- [Playwright: web server](https://playwright.dev/docs/test-webserver): the `env` option.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: 'E2E: Never Copy .env.e2e.local to .env.local'
  origin: unknown
  backed_by: incident
```

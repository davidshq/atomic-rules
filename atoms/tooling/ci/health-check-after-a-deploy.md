---
number: 367
id: tooling/health-check-after-a-deploy
title: A health check after each deploy
kind: guard
summary: 'The deploy job ends by fetching the live site: status 200, the app''s root element in the page, and the deployed script free of the missing-settings error.'
scope: stack
applies_to: [web]
tags: [ci, deployment, production]
params:
  site_url: the address of the live site
requires: []
conflicts: []
related:
  - tooling/verify-the-bundle-holds-its-settings
  - safety/deploy-only-the-commit-ci-passed
enforced_by: []
status: draft
---

## Check

After deploying, the deploy job checks the live address, `{{site_url}}`, and fails if one of these
does not hold:

- the page answers with status 200;
- the HTML contains the app's root element, so it is the app and not a host's error page;
- the main script the page refers to can be fetched, and does not contain the text of the app's
  "missing settings" error.

A host can take up to a minute to serve the new version everywhere, so retry for a short time before
failing.

## Why

The host reports a deploy as done when the files are uploaded. Whether the site works is a different
question, and a single-page app answers 200 for a page that will render nothing.

## Notes

The check does not run the script, so an error at run time gets past it. A browser smoke test
against the live site covers that. The source only warns when it cannot find the script; failing is
safer.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/canary-watch/SKILL.md#L1)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/setup-deploy/SKILL.md#L97) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .github/workflows/deploy.yml
  locator: Post-deploy health check step
  origin: unknown
  backed_by: stated
  date: 2026-03-20
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/POST_DEPLOY_TESTING_PLAN.md
  locator: Current state (inventory)
  origin: unknown
  backed_by: stated
```

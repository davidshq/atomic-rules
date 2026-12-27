---
number: 333
id: testing/screenshot-tests-capture-only-fixture-controlled-content
title: Screenshot tests capture only what the fixture controls
kind: rule
summary: A pixel comparison excludes data others change; check that behaviorally, and update baselines only for affected tests, inspecting each.
scope: universal
applies_to: []
tags: [visual-regression, fixtures, screenshots]
params: {}
requires: []
conflicts: []
related:
  - testing/never-weaken-a-check-to-make-it-pass
  - testing/look-at-every-screenshot-you-cite
  - testing/unit-tests-run-with-the-network-off
enforced_by: []
status: draft
---

## Rule

- A screenshot assertion captures only what a fixed fixture controls. Leave out account-wide data that
  other tests or people change: recent-items menus, index pages, live search results. Assert those
  areas by behavior instead, and stub the data when a test needs a particular state.
- When the page shows results from an outside service, point the fixture at a recorded copy of the
  responses instead of the live service, so the content is fixed by construction rather than by
  everyone's care. Recreate the recording when it is lost; do not fall back to the live service.
- Before trusting a baseline comparison, confirm that the fixture id still points at the record you
  expect; ids in a shared database drift as it is reseeded or edited.
- For an intended visual change, update the baselines of the affected tests only, inspect every changed
  image, then rerun the comparison.

## Why

A screenshot of data the test does not own fails whenever anyone else uses the database, and a suite
that fails for no reason gets its baselines regenerated without looking, which defeats it.

## Seen in practice

In the source's shared development database, the record with id 1 was at one time a case with ten
queries and later a nearly empty one, so baselines regenerated against it compared different content.

## Further reading

- [Playwright: visual comparisons](https://playwright.dev/docs/test-snapshots): `stylePath` hides parts of the
  page that change.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Playwright E2E, "Screenshot only what the static fixture controls" and the QUEPID_E2E_CASE_ID note; Routine visual regression checks
  origin: unknown
  backed_by: incident
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: test/playwright/case_helpers.ts
  locator: comment above RICH_CASE_FIXTURE_ID
  origin: unknown
  backed_by: incident
```

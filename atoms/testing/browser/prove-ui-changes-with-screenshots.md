---
number: 321
id: testing/prove-ui-changes-with-screenshots
title: Prove a user-visible change with screenshots
kind: rule
summary: For any change a user can see, drive the app in a real browser and capture screenshots as proof; never substitute a description or memory of how it looks.
scope: stack
applies_to: [web]
tags: [screenshots, ui, verification]
params: {}
requires: []
conflicts: []
related:
  - testing/look-at-every-screenshot-you-cite
  - review/pr-screenshots-for-visible-changes
  - web/check-rendered-visibility-not-presence
  - web/ui-mockups-as-dated-html-files
  - web/critique-the-design-of-a-visible-change
  - testing/offer-a-signed-in-view-of-the-change
enforced_by: []
status: draft
---

## Rule

For any user-visible change, prove the behavior with screenshots from the running app, driven through a
real browser. Capture the affected flow before editing and repeat the same steps after, capturing every
state that matters: dialog open and closed, section expanded, success and error. A description in prose,
or a recollection of how the page looked, is not proof.

Snapshots of the page's structure are for driving clicks; the screenshot is the evidence.

## Why

An agent can describe a page it believes it built, correctly in every detail but the one that broke.
A screenshot shows what the browser actually rendered, and lets the user check it in seconds.

## Variants

A second source does this after each commit that changes the interface: it works out the affected
routes from the changed files, opens at least one page for each shared component, and says so when a
page needs a sign-in it does not have.

## Notes

The rule arrived in a maintainer's commit titled as adding browser notes for the agent, which is the
`user` origin here.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: UI changes — screenshots via Playwright MCP, "For any user-visible change…"
  origin: user
  backed_by: stated
  date: 2026-05-28
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/screenshot_review.md
  locator: Capture and verification, first bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/design-system.mdc
  locator: After a visible UI change paragraph, screenshot sentence
  origin: user
  backed_by: incident
  date: 2026-11-02
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/skills/post-commit-ui-browser/SKILL.md
  locator: Workflow
  origin: unknown
  backed_by: stated
```

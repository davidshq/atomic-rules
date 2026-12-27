---
number: 458
id: web/the-page-title-names-the-view
title: The page title names the view
kind: rule
summary: Each route sets the document title to its own name followed by the product's, matching the visible heading.
scope: stack
applies_to: [web]
tags: [accessibility, navigation]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
enforced_by: []
status: draft
---

## Rule

Every route sets `document.title` to `<view> - <product>`, through one helper. The first part
matches the main heading on the page.

In an app without page loads, also tell screen readers that the view changed: move the focus to the main
heading, or put the title into a live region. Some frameworks, such as Next.js, already do this.

## Why

In an app without page loads the title stays the same unless code changes it. Tabs, history and
bookmarks then all have one name. A new title alone is not announced either.

## Notes

Corrected in review (2026-12-23): the source implies that the title is enough for a screen reader. The
step that announces the view was added.

## Further reading

- [WCAG: Page Titled](https://www.w3.org/WAI/WCAG22/Understanding/page-titled.html): what a title does for the user.
- [React Router: Accessibility](https://reactrouter.com/how-to/accessibility): moving the focus and announcing
  the change when the route changes.
- [Next.js: Accessibility](https://nextjs.org/docs/architecture/accessibility): its route announcer reads the
  title of the new view.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/angular-developer/references/define-routes.md#L43)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/accessibility-auditor.md#L48) (part)
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/references/system.md#L237) (part)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/title-unique/SKILL.md#L30) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/design-system/accessibility.md
  locator: Document defaults
  origin: unknown
  backed_by: stated
```

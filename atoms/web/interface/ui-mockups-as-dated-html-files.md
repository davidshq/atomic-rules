---
number: 460
id: web/ui-mockups-as-dated-html-files
title: UI mockups are dated HTML files opened for the user
kind: procedure
summary: Make UI mockups as date-prefixed HTML files, screenshot the full page, critique and fix, then offer to open them in the user's browser.
scope: universal
applies_to: []
tags: [mockups, design, ui]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-ui-changes-with-screenshots
  - web/design-tokens-not-literals
  - testing/offer-a-signed-in-view-of-the-change
  - web/critique-the-design-of-a-visible-change
  - safety/no-runs-that-interrupt-the-user
enforced_by: []
status: draft
---

## Steps

1. Write the mockup as an HTML file in the scratch folder, named with a leading `YYYY-MM-DD-HHMM-` from
   the system clock. A real revision gets a new name, not an in-file "updated" stamp.
2. Take colors from the app's design tokens by name, not from the previous mockup's hex values.
3. Keep the app frame to what a user would see. Notes about the design go outside it, marked
   "Mockup note:". Show current and proposed states side by side, old on the left.
4. Take a full-page screenshot.
5. Run a design critique on the screenshot and report its findings in chat: what you fixed and what you
   left, and why. Fix obvious layout bugs in the same turn. Then offer to open the mockup in the user's own
   browser, and open it only after a yes, through a local HTTP URL (not `file://`, which fails on a remote
   session). One yes covers later versions of the same mockup.
6. Before planning UI work, list existing mockups for that surface and read them. Cite them or say there
   were none. Where a mockup and the spec disagree, the spec wins.

## Why

Mockups delivered as a path in chat go unopened, and palettes copied mockup to mockup drift away from the
app.

## Seen in practice

Five mockups each passed a layout check and were all rejected by the maintainer as cluttered, because
nothing in the procedure asked whether they looked right. The critique step was added after that session.

## Notes

Corrected in review (2026-12-26): the source opens the mockup without asking, which contradicted
`safety/no-runs-that-interrupt-the-user`.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/ui-canvas/SKILL.md#L12) (part)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/plan-design-review/SKILL.md#L330) (part)
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/visual-companion.md#L11) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/scratchpad-mockups/SKILL.md
  locator: whole skill
  origin: unknown
  backed_by: incident
  date: 2026-11-02
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/openspec-ui-scratchpad-mockups.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-07-28
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: scratchpad-mockups critique pass entry
  origin: user
  backed_by: incident
  date: 2026-11-02
```

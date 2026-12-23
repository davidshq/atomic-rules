---
id: web/extension-workers-keep-no-state-in-memory
title: An extension's service worker keeps no state in memory
kind: rule
summary: The browser can stop an extension's background worker at any time; keep what must last in extension storage and read it back on each event.
scope: stack
applies_to: [browser-extension]
tags: [service-worker, state]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

In a Manifest V3 browser extension, the browser may stop the background service worker whenever it
is idle, and start it again for the next event. Do not rely on global variables there. Keep anything
that must last in `chrome.storage`, and read it back when an event arrives. The worker has no DOM.

## Why

Global state seems to work during development, because open developer tools keep the worker alive.
For users it disappears after a short idle time.

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .github/copilot-instructions.md
  locator: Important Gotchas, item 1; Project Overview, Key Constraint
  origin: unknown
  backed_by: stated
```

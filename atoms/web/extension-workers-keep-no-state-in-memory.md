---
number: 427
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

Two more things do not survive a stop:

- Event listeners: register them at the top level of the script, not inside a callback or a promise.
  Otherwise the event that starts the worker can be missed.
- Timers: use `chrome.alarms` instead of a long `setTimeout` or `setInterval`.

## Why

Global state seems to work during development, because open developer tools keep the worker alive.
For users it disappears after a short idle time.

## Notes

Added in review (2026-12-23), not in the source: event listeners and timers.

## Further reading

- [Chrome: extension service worker lifecycle](https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle):
  when the browser stops the worker (normally after 30 seconds without an event), and that global
  variables are lost.
- [Chrome: migrate to a service worker](https://developer.chrome.com/docs/extensions/develop/migrate/to-service-workers):
  registering listeners synchronously, and alarms in place of timers.

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .github/copilot-instructions.md
  locator: Important Gotchas, item 1; Project Overview, Key Constraint
  origin: unknown
  backed_by: stated
```

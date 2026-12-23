---
id: web/extensions-ask-for-the-fewest-permissions
title: Extensions ask for the fewest permissions
kind: rule
summary: 'Request only what the core feature needs: named hosts rather than all sites, `activeTab` for the current tab, optional permissions for extras.'
scope: stack
applies_to: [browser-extension]
tags: [permissions, security]
params: {}
requires: []
conflicts: []
related:
  - web/never-put-untrusted-text-into-html
enforced_by: []
status: draft
---

## Rule

- Name the hosts the extension works on. Do not ask for `<all_urls>` unless it really works
  everywhere.
- For an action on the current tab after a click, use `activeTab`.
- Declare what only some features need as an optional permission, and ask for it when the user turns
  the feature on.
- Expose files in `web_accessible_resources` one by one and only to the sites that need them.
- When a change adds a permission, say so in the pull request, with the reason.

## Why

A stolen or faulty extension can do whatever it was allowed to do. Broad permissions also frighten
users away at installation, and make the store's review longer.

## Notes

The last bullet was added in extraction.

## Further reading

- [Chrome: declare permissions](https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions):
  required and optional permissions.
- [Chrome: activeTab](https://developer.chrome.com/docs/extensions/develop/concepts/activeTab): temporary
  access to the current tab.
- [Chrome: web accessible resources](https://developer.chrome.com/docs/extensions/reference/manifest/web-accessible-resources):
  why exposed files let a site recognize or attack the extension.

## Sources

```yaml
- repo: davidshq/chatgpt-better
  commit: a4327bf3a35e
  path: WEB_EXTENSION_BEST_PRACTICES.md
  locator: Permissions; Web Accessible Resources
  origin: unknown
  backed_by: stated
```

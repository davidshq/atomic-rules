---
number: 448
id: web/prevent-xss
title: 'Prevent XSS: never put untrusted text into HTML'
kind: rule
summary: Show text you did not write with `textContent` or the framework's normal output, never `innerHTML` or `dangerouslySetInnerHTML`; never use `eval`.
scope: stack
applies_to: [web, browser-extension]
tags: [security, xss]
params: {}
requires: []
conflicts: []
related:
  - web/check-a-links-protocol-before-rendering-it
  - web/store-formatted-text-as-source-not-html
enforced_by: []
status: draft
---

## Rule

Text from a user, a page, a service or the database reaches the screen through `textContent`,
`createElement` or the framework's normal output, which escapes it. Do not pass it to `innerHTML`,
`dangerouslySetInnerHTML`, `insertAdjacentHTML` or `eval`. When you put it into another kind of
output, such as an HTML e-mail, escape it for that output.

If the feature must show formatted HTML from outside, such as an imported article, pass it through a
maintained sanitizer (for example DOMPurify) right before it is inserted, and change nothing in it
afterwards. Never write the filter yourself.

## Why

Any markup in the text runs as part of your page, with the user's session. In a browser extension it
runs with the extension's permissions.

## Notes

Added in review (2026-12-23), not in the source: the sanitizer, for HTML that must be shown.

## Further reading

- [OWASP: Cross Site Scripting Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html):
  the safe way to output text in each place, and the gaps that frameworks leave.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/security-and-hardening/SKILL.md#L48)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/typescript-reviewer.md#L40)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/ts_js_tsx_jsx.md#L36)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/content-security-policy/references/rule.md#L336)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/docs/adr-live-variant-mode.md#L234) (part)

## Sources

```yaml
- repo: davidshq/chatgpt-better
  commit: a4327bf3a35e
  path: WEB_EXTENSION_BEST_PRACTICES.md
  locator: Code Security
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/DEVELOPMENT.md
  locator: XSS Prevention
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/security-input-xss.md
  locator: 'Default web client: XSS-safe rendering'
  origin: unknown
  backed_by: stated
```

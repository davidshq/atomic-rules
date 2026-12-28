---
number: 448
id: web/prevent-xss
title: 'Prevent XSS: never put untrusted text into HTML, or an unchecked address into a link'
kind: rule
summary: Show text you did not write with `textContent` or the framework's normal output, never `innerHTML`; let only http and https addresses into an `href`.
scope: stack
applies_to: [web, browser-extension]
tags: [security, xss, urls, validation]
params: {}
requires: []
conflicts: []
related:
  - code/validate-at-the-boundary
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

Before an address from a user, the database or an outside service becomes an `href`, pass it through one
helper that parses it and returns it only if the protocol is `http:` or `https:`. If the helper returns
nothing, render the text without a link. Add `mailto:` or `tel:` to the allowed list only if the feature
needs them.

## Why

Any markup in the text runs as part of your page, with the user's session. In a browser extension it
runs with the extension's permissions. A `javascript:` address in an `href` runs as code when it is clicked,
and escaping the text does not change that.

## Notes

Added in review (2026-12-23), not in the source: the sanitizer, for HTML that must be shown.

Merged in review (2026-12-26): `web/check-a-links-protocol-before-rendering-it` was folded into this
atom.

## Further reading

- [OWASP: Cross Site Scripting Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html):
  the safe way to output text in each place, and the gaps that frameworks leave.
  React 19 blocks `javascript:` addresses, but that does not replace the app's own check.
- [MDN: javascript: URLs](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/javascript): what
  the browser does with such an address.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/security-and-hardening/SKILL.md#L48):
  "Encode output to prevent XSS (use framework auto-escaping, don't bypass it)"
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/typescript-reviewer.md#L40): "Unsanitised user input assigned to `innerHTML`, `dangerouslySetInnerHTML`"
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/ts_js_tsx_jsx.md#L36): "Using innerHTML to directly insert user input is prohibited"
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/docs/adr-live-variant-mode.md#L234) (part): "all browser UI built with `createElement` and `textContent`"
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/content-security-policy/references/rule.md#L336) (part), in a rule on content security policy:
  "Sanitize before `innerHTML`"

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
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: URL Protocol Validation for href (XSS Prevention)
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/security-input-xss.md
  locator: 'Default web client: XSS-safe rendering, item 4'
  origin: unknown
  backed_by: stated
```

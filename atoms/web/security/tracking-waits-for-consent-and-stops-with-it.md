---
number: 459
id: web/tracking-waits-for-consent-and-stops-with-it
title: Tracking waits for consent and stops when it is withdrawn
kind: rule
summary: Start analytics, marketing or error reporting only after consent, and switch the running client off when the user withdraws it.
scope: stack
applies_to: [web]
tags: [privacy, consent, third-party]
params:
  consent_source: the hook or module that says whether the user has consented
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

- Anything that is not essential to the service (analytics, advertising, A/B tests, session replay,
  error reporting to an outside service) starts only once the user has consented. Read consent from
  the app's one consent hook, `{{consent_source}}`.
- When consent is withdrawn, switch off the client that is already running. Not starting it next
  time is not enough.
- Whoever adds such a feature adds both halves in the same change.
- A repair or a sync of a profile never turns a marketing opt-in on. Only the user does.

## Why

Consent can be withdrawn at any time, and a script that was started earlier goes on sending until
something stops it. The banner then says one thing while the page does another.

## Notes

What counts as essential is a legal question for the project. The source treats sign-in and stored
preferences as essential.

## Further reading

- [GDPR, article 7](https://gdpr-info.eu/art-7-gdpr/): consent can be withdrawn at any time, as easily as it
  was given.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/cookie-consent/SKILL.md#L32)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/ai-local-standards.mdc
  locator: GDPR Cookie Consent
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Disable Sentry when cookie consent is withdrawn
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Do not overwrite marketing/newsletter preferences in repair profile updates
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/dos-and-donts-standards.mdc
  locator: Do, gate non-essential tracking
  origin: unknown
  backed_by: stated
```

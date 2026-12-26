---
number: 429
id: web/generic-message-only-for-wrong-credentials
title: A generic sign-in error only for wrong credentials
kind: rule
summary: Answer a wrong user name or password with one generic message, but report network failures, rate limits and outages as what they are.
scope: stack
applies_to: [web]
tags: [security, copy, errors]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

- When the credentials are wrong, show one message, such as "Invalid email or password". Never say
  which half was wrong or whether the account exists.
- When sign-in fails for another reason (no network, too many attempts, a server error), say so.
  Name a limit or a lock only if an address without an account gets the same message.
- Password reset and sign-up do not reveal it either: answer "If this address has an account, we sent an
  e-mail".
- Tell the cases apart by the error's status or code, not by its text.

## Why

Saying that an account does not exist lets anyone test which addresses have one. Showing the same
message for an outage sends users off to reset a password that was right.

## Notes

The source also accepts a match on the message. This atom asks for the status or code, because texts
change.

Added in review (2026-12-23), not in the source: when a limit may be named, and password reset and
sign-up.

## Further reading

- [OWASP: Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html): the
  same message for a wrong user, a wrong password and a locked account, at sign-in and password reset.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: 'Auth Sign-In: Generic for Credentials, Specific for Network/Service Errors'
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/security-standards.mdc
  locator: Error handling security
  origin: unknown
  backed_by: stated
```

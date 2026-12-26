---
number: 336
id: testing/signup-tests-use-inboxes-that-exist
title: Sign-up tests use inboxes that exist
kind: rule
summary: Test e-mail goes to a local mail catcher or to an inbox that can receive it; without either the test skips, and never uses a made-up address.
scope: universal
applies_to: []
tags: [e2e, third-party, fixtures]
params:
  inbox_service: the disposable-inbox service the tests use
requires: []
conflicts: []
related:
  - testing/skip-and-say-so-when-the-test-service-is-missing
enforced_by: []
status: draft
---

## Rule

Point the sending side at a local mail catcher, such as Mailpit, where you can: nothing leaves the
machine. A test that must make the system send real e-mail (sign-up, password reset, invitations) uses an
address from a disposable-inbox service, `{{inbox_service}}`, or the mail provider's own test addresses.
When the service is not configured, the test
skips with a clear reason. Never fall back to `@example.com` or another address that cannot receive
mail, not even when the account is then confirmed through an admin API: the message has already been
sent.

## Why

Mail to an address that does not exist bounces. The mail provider counts bounces against the sender,
so a test suite can get the product's real mail marked as spam or its sending suspended.

## Variants

The source uses MailSlurp.

## Notes

Changed in review (2026-12-23): the mail catcher comes first; before, it was only a variant. The provider's
test addresses were added.

## Further reading

- [Resend: test e-mails](https://resend.com/docs/dashboard/emails/send-test-emails): mail to addresses that
  bounce harms the sender's reputation, and one provider's test addresses.
- [Mailpit](https://mailpit.axllent.org/): a local mail catcher with an API for tests.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/mailtrap-email-integration/SKILL.md#L63) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: 'E2E Signup Tests: Never Use @example.com Emails'
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/testing-local-standards.mdc
  locator: E2E flows that need real email (MailSlurp)
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/TESTING.md
  locator: E2E tests requiring email confirmation
  origin: unknown
  backed_by: stated
```

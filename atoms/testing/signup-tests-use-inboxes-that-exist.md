---
id: testing/signup-tests-use-inboxes-that-exist
title: Sign-up tests use inboxes that exist
kind: rule
summary: A test that triggers real e-mail uses a disposable inbox that can receive it; without one it skips, and never falls back to a made-up address.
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

A test that makes the system send real e-mail (sign-up, password reset, invitations) uses an address
from a disposable-inbox service, `{{inbox_service}}`. When the service is not configured, the test
skips with a clear reason. Never fall back to `@example.com` or another address that cannot receive
mail, not even when the account is then confirmed through an admin API: the message has already been
sent.

## Why

Mail to an address that does not exist bounces. The mail provider counts bounces against the sender,
so a test suite can get the product's real mail marked as spam or its sending suspended.

## Variants

The source uses MailSlurp. A local mail catcher that never delivers avoids the problem where the
sending side can be pointed at it.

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

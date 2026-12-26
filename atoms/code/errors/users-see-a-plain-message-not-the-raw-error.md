---
number: 93
id: code/users-see-a-plain-message-not-the-raw-error
title: Users see a plain message, not the raw error
kind: rule
summary: Never show users a raw exception; pass every caught error through one handler that sorts it by kind and returns a clear message, and log the details.
scope: universal
applies_to: []
tags: [errors, ui-text]
params:
  error_handler: the function that turns errors into messages for users
requires: []
conflicts: []
related:
  - code/centralize-shared-copy-not-every-label
  - code/no-success-message-after-a-failure
enforced_by: []
status: draft
---

## Rule

Pass each caught error through the project's one error handler, `{{error_handler}}`. It sorts the
error by kind (network, sign-in, validation and so on), logs the technical details, and returns a
message that says in plain words what happened and what the user can do. Show the user that message,
never the raw error.

## Why

Raw errors are written for developers. They tell the user nothing to do, and they can expose
internals. With one handler the wording and the decision to retry are made in one place.

## Further reading

- [Error handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html): shows
  what a raw error gives away to an attacker, and how to answer instead.

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .github/copilot-instructions.md
  locator: Error Handling - Consistent Approach; Important Gotchas, item 5
  origin: unknown
  backed_by: stated
```

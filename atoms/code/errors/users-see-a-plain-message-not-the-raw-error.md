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

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/flutter-dart-code-review/SKILL.md#L349)
- [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/break-ui/CATALOG.md#L117)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/critique-rubric.md#L283)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/stack-trace-exposure/SKILL.md#L30)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/pr-review-toolkit/agents/silent-failure-hunter.md#L48) (part)

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .github/copilot-instructions.md
  locator: Error Handling - Consistent Approach; Important Gotchas, item 5
  origin: unknown
  backed_by: stated
```

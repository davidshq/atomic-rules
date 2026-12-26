---
number: 69
id: code/prevent-command-injection
title: 'Prevent command injection: pass arguments as a list, not as a shell string'
kind: rule
summary: Start another program with a list of arguments and no shell; never build a command line by joining text that came from outside.
scope: universal
applies_to: []
tags: [security, processes]
params: {}
requires: []
conflicts: []
related:
  - code/child-process-handlers-settle-once
  - bash/quote-expansions-and-build-lists-in-arrays
enforced_by: []
status: draft
---

## Rule

- Start a program with its name and a list of arguments (`execFile`, `subprocess.run([...])`),
  without a shell in between.
- Never join a value from a user, a file or a service into a command line.
- A value that starts with `-` can still be read as an option. Put `--` before the values if the
  program supports it, and otherwise reject such a value.
- Where a function of the language does the work, such as deleting or listing files, use it instead
  of a shell command.
- Resolve a path built from outside input, and check that it is still inside the folder it belongs
  to.

## Why

In a shell string, `;`, `|` and `$( )` in a value start another command. In a list the value stays
one argument, and no shell reads it.

## Notes

Added in review (2026-12-23), not in the source: the bullet on `--`. In a test, the value
`--output=<file>` passed to `git diff` in a list wrote that file.

## Further reading

- [OS command injection defense](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html):
  prefer the language's own functions, then separate arguments, then checked input.
- [CWE-88](https://cwe.mitre.org/data/definitions/88.html): argument injection, with real cases of an
  option slipped in as a value.

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/SECURITY_MODEL.md
  locator: Security Considerations; Recommendations for Programmers
  origin: unknown
  backed_by: stated
```

---
id: code/pass-arguments-as-a-list-not-a-shell-string
title: Pass arguments as a list, not as a shell string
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
- Where a function of the language does the work, such as deleting or listing files, use it instead
  of a shell command.
- Resolve a path built from outside input, and check that it is still inside the folder it belongs
  to.

## Why

In a shell string, `;`, `|` and `$( )` in a value start another command. In a list the value stays
one argument, whatever it holds.

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/SECURITY_MODEL.md
  locator: Security Considerations; Recommendations for Programmers
  origin: unknown
  backed_by: stated
```

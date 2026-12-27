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

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/python-reviewer.md#L29)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/python.md#L72)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/mcp-server-dev/skills/build-mcpb/references/local-security.md#L81)
- [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/blob/ff8913ca900023b4b50b7d0db54fb9c321d7d29f/skills/security-audit/ATTACK-CLASSES.md#L209)
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/openspec/specs/cli-feedback/spec.md#L9)
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/docs/workflows/expressions.md#L128) (part)

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/SECURITY_MODEL.md
  locator: Security Considerations; Recommendations for Programmers
  origin: unknown
  backed_by: stated
```

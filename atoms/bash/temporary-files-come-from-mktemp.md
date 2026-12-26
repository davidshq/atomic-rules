---
number: 17
id: bash/temporary-files-come-from-mktemp
title: Temporary files come from mktemp
kind: rule
summary: Create temporary files and folders only with `mktemp`, never under a name you made up, and remove them in an exit trap.
scope: stack
applies_to: [bash]
tags: [files, cleanup, security]
params: {}
requires: []
conflicts: []
related:
  - bash/exit-traps-finish-and-keep-the-exit-code
  - code/atomic-file-writes
enforced_by: []
status: draft
---

## Rule

- Create a temporary file with `mktemp` and a folder with `mktemp -d`. Never use a fixed or
  guessable name such as `/tmp/myscript.$$`.
- Register the trap that removes it as soon as it exists.
- Use the private permissions `mktemp` gives, and do not widen them for a file with sensitive data.
- Do not keep state in a temporary folder. It is emptied, often at each restart.

## Why

Two runs that use the same name overwrite each other. On a shared machine, another user can put a
link under a name that can be guessed, and the script then writes wherever the link points.

## Further reading

- [systemd, Using /tmp/ and /var/tmp/ Safely](https://systemd.io/TEMPORARY_DIRECTORIES/): why a
  guessable name in a shared temporary folder is a security hole.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/web-perimeter-owasp-2025-audit/SKILL.md#L28)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/nushell.md#L39)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-security/agents/patch-verifier.md#L40)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/skill-anatomy.md#L146) (part)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-code-fixer.md#L299) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Temporary File Creation; Security Checklist
  origin: unknown
  backed_by: stated
```

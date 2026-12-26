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
  - code/write-state-files-atomically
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

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Temporary File Creation; Security Checklist
  origin: unknown
  backed_by: stated
```

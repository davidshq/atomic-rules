---
number: 516
id: code/temporary-files
title: Temporary files get a name nobody can guess, and are always removed
kind: rule
summary: Create temporary files with the platform's own function for it, never under a fixed or guessable name, and remove them when the work ends, also when it fails.
scope: universal
applies_to: []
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

- Create a temporary file or folder with the function the language or platform has for it, which
  picks an unused name and creates the file in one step. Do not build the name yourself, not even from a
  process id or the time. In Bash the function is `mktemp`, or `mktemp -d` for a folder.
- Remove it when the work ends, also when the work fails: in the language's clean-up block, or by a helper
  that removes it on its own. In Bash, set an `EXIT` trap as soon as the file exists.
- Keep the private permissions the function gives, and do not widen them for a file with sensitive data.
- Do not keep anything in a temporary folder that must last. It is emptied, often at each restart.

## Why

Two runs that use the same name overwrite each other. On a shared machine, another user can put a
link under a name that can be guessed, and the program then writes wherever the link points. Files that
are not removed after a failure pile up, and may hold data that nobody meant to keep.

## Notes

`bash/exit-traps-finish-and-keep-the-exit-code` says how to write the trap.

Added in review (2026-12-26), not in the source: the general form. The source states the rule for Bash
only, and the Bash atom made from it was merged into this one.

## Further reading

- [Python, tempfile](https://docs.python.org/3/library/tempfile.html): `mkstemp()` creates the file with no race condition, and the
  high-level helpers clean up on their own.
- [systemd, Using /tmp/ and /var/tmp/ Safely](https://systemd.io/TEMPORARY_DIRECTORIES/): why a
  guessable name in a shared temporary folder is a security hole.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/web-perimeter-owasp-2025-audit/SKILL.md#L28), in a web security audit run with curl: "Use a private `mktemp -d` working
  directory with `trap` cleanup ... never write to predictable shared `/tmp` filenames"
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/nushell.md#L39), in a review checklist for Nushell scripts:
  "Temp files created with built-in `mktemp`, not predictable paths"
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-security/agents/patch-verifier.md#L40), in instructions for an agent that tests patches:
  "Put every file you write in one new `mktemp -d` folder, never in a folder you name yourself"
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/skill-anatomy.md#L146) (part), in rules for a skill's Bash scripts:
  "Include a cleanup trap for temporary files."
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-code-fixer.md#L299) (part), in steps that create a git worktree: "The `mktemp` suffix ensures
  concurrent runs for the same phase do not collide."

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Temporary File Creation; Security Checklist
  origin: unknown
  backed_by: stated
```

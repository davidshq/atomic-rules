---
number: 8
id: bash/lint-with-shellcheck-and-format-with-shfmt
title: ShellCheck and shfmt settle Bash style
kind: rule
summary: Run ShellCheck and shfmt on every Bash file, in the commit hook or CI; write no style rules or checks of your own for what they cover.
scope: stack
applies_to: [bash]
tags: [lint, formatting]
params: {}
requires: []
conflicts: []
related:
  - code/every-exception-carries-its-reason
  - tooling/versioned-pre-commit-hook-installed-by-setup
enforced_by: []
status: draft
---

## Rule

Every Bash file passes `shellcheck` and is formatted with `shfmt`, with one configuration that is
kept in the repo. Run both in the commit hook or in CI. Fix a warning instead of disabling it; where
it is wrong, disable that one code on that one line, with the reason. Do not write a checker of your
own for something these tools report.

## Why

Most Bash mistakes look correct to a reader, and an agent repeats them from what it has seen.
ShellCheck finds unquoted expansions, hidden exit codes and loops that run in a subshell every time.

## Notes

These rules have no atom of their own, because ShellCheck reports them:

- declare a local variable apart from the command that fills it (SC2155; was atom 3);
- do not loop over the output of `ls` or `find` (SC2045, SC2044; was atom 10);
- quote every expansion, and keep lists in arrays (SC2086; was atom 12).

Added in review (2026-12-25), not in the source: this list.

## Further reading

- [Google Shell Style Guide, ShellCheck](https://google.github.io/styleguide/shellguide.html#s6.1-shellcheck): recommends ShellCheck for all scripts,
  large or small.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/plankton-code-quality/SKILL.md#L106), in a table of the linters its hooks need:
  "Shell | `shellcheck`, `shfmt`"
- [ghostty-org/ghostty](https://github.com/ghostty-org/ghostty/blob/3b9972e41e7644502d808d324c3ba61697d490cd/HACKING.md#L169) (part): "Bash scripts are checked with ShellCheck in CI."
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/CONTRIBUTING.md#L338) (part): "ShellCheck step currently reports and blocks only error-severity findings"
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/wizard/SKILL.md#L41) (part), in a skill that writes setup scripts: "run `shellcheck` if available"
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/nodejs-core/rules/build-and-test-workflow.md#L124) (part), in a Node.js build guide: "Shell scripts with shellcheck"

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: ShellCheck; shfmt; Project enforcement
  origin: unknown
  backed_by: stated
```

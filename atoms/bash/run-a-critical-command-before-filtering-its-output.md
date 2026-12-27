---
number: 14
id: bash/run-a-critical-command-before-filtering-its-output
title: Run a critical command first, then filter its output
kind: rule
summary: When a command's failure matters, store its output and status first and filter the stored text; do not pipe it straight into `grep` or `head`.
scope: stack
applies_to: [bash]
tags: [pipelines, errors]
params: {}
requires: []
conflicts: []
related:
  - tooling/no-pipe-before-and-and-when-the-next-step-mutates
  - bash/know-where-set-e-does-not-stop
enforced_by: []
status: draft
---

## Rule

```bash
if ! out=$(critical_command); then
    echo "critical_command failed" >&2
    return 1
fi
if ! grep -F -- "$name" <<< "$out"; then
    echo "nothing found for $name" >&2
fi
```

Do not write `critical_command | grep ...` and then judge the command by the result. With `pipefail`
the pipeline does report the failure, but it does not say which part failed. It also reports one
when `grep -q` or `head` stops reading early and the first command is ended by a broken pipe.

Handle the filter's status as well: `grep` returns 1 when it finds nothing, and under `set -e` a bare
`grep` then ends the script without a message.

## Why

"The command failed" and "the command found nothing" need different reactions. A pipeline mixes them
into one status.

## Notes

The source says that with `pipefail` a pipeline returns the last command's status. It returns the
status of the last command that failed. The broken pipe case was added in extraction; both were run
in Bash 5.3.

Corrected in review (2026-12-23): the example ended in a bare `grep`, which stopped a script under
`set -e` when nothing was found.

## Further reading

- [BashFAQ/105](https://mywiki.wooledge.org/BashFAQ/105): `pipefail` can report a failure that depends on timing when `head` stops
  reading early.

## In other rule sets

- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-test.md#L244), in a workflow that tests bug fixes: "For all commands, capture the original
  exit code before filtering output; successful log filtering must not hide command failure."

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Avoid Masking Command Failures in Pipelines'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 41
  origin: unknown
  backed_by: incident
```

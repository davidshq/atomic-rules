---
number: 395
id: tooling/tee-dont-hide-command-output
title: Keep command output where the user can see it
kind: rule
summary: Let command output stream in a terminal the user can open; capture with tee, never a log only the agent reads; chat gets the conclusion, not the log.
scope: universal
applies_to: []
tags: [shell, output, transparency]
params: {}
requires: []
conflicts: []
related:
  - testing/read-the-log-never-rerun-to-read
  - tooling/detach-multi-hour-jobs-from-the-agent-shell
enforced_by: []
status: draft
---

## Rule

- Run commands so their output reaches a terminal the user can watch.
- To keep a log, use `tee`, so the same stream stays visible. Do not redirect output to a file only you
  read. Set `set -o pipefail` in the same shell: otherwise the exit status is that of `tee`, and a
  failed command looks successful.
- In chat, give the conclusion and the lines that matter, not a pasted log.

## Why

Output hidden in an agent-only file leaves the user unable to check what happened, and a log pasted
into chat buries the answer. With `tee` you get both: a file the agent can read without rerunning, and a
stream the user can follow.

## Notes

Added in review (2026-12-23), not in the source: the sentence on `pipefail`.

## Further reading

- [bash(1)](https://man7.org/linux/man-pages/man1/bash.1.html): a pipeline returns the status of its last
  command unless `pipefail` is set.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/terminal-output-preference.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-06-29
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/terminal-output-preference-details.mdc
  locator: first paragraph
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/rules/playwright-e2e.mdc
  locator: Run commands (never hide output)
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/testing.mdc
  locator: first bullet; "Ensure tests stream output"
  origin: unknown
  backed_by: stated
- repo: o19s/hello-ltr
  commit: 39365b384377
  path: .cursorrules
  locator: '"When running tests, make sure the output is streamed"'
  origin: user
  backed_by: stated
```

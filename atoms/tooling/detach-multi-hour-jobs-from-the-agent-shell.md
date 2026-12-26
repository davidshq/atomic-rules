---
number: 361
id: tooling/detach-multi-hour-jobs-from-the-agent-shell
title: Detach multi-hour jobs from the agent shell
kind: rule
summary: Start a job that runs for hours in a session of its own (setsid) with a log the user can tail; never as the agent shell's background child.
scope: universal
applies_to: []
tags: [shell, long-runs, background-processes]
params: {}
requires: []
conflicts: []
related:
  - tooling/tee-dont-hide-command-output
  - workflow/keep-working-while-a-run-goes
enforced_by: []
status: draft
---

## Rule

- A job that runs for hours (mutation testing, a full data migration) is started in a session of its
  own: `setsid nohup <command> >> <log> 2>&1 </dev/null &`, with the log in a place the user can
  `tail -f`. `nohup` alone is not enough: it ignores only the hangup signal, and the job stays in the
  shell's process group, which a harness may stop as a whole.
- Do not start it as your shell's own background job.
- Afterwards, do not kill, wait on or re-parent that process unless the user asks.

## Why

A background job of the agent's shell is still the harness's child, and it is killed when the session
moves on.

## Seen in practice

Mutation runs were aborted that way at about five minutes and again at 14 percent, even after crash
recovery was wired in, and each restart looked to the user as if the agent had ended it.

## Notes

Corrected in review (2026-12-23): the source offered `nohup` alone as enough. In a test, stopping the
shell's process group ended the `nohup` job and left the `setsid` job running.

## Further reading

- [setsid(1)](https://man7.org/linux/man-pages/man1/setsid.1.html): runs a program in a new session.
- [nohup(1)](https://man7.org/linux/man-pages/man1/nohup.1.html): makes a command ignore hangup signals,
  and no others.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/terminal-output-preference-details.mdc
  locator: table, last row
  origin: unknown
  backed_by: incident
  date: 2026-09-08
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: terminal-output-preference entry, material change
  origin: unknown
  backed_by: incident
  date: 2026-09-08
```

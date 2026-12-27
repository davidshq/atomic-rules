---
number: 83
id: code/scheduled-runs-hold-a-lock
title: Scheduled runs hold a lock
kind: rule
summary: A job started on a schedule takes a lock before it does anything and ends if another run holds it; a crashed run must not leave the lock behind.
scope: universal
applies_to: []
tags: [cron, concurrency]
params: {}
requires: []
conflicts: []
related:
  - code/atomic-file-writes
  - bash/exit-traps-finish-and-keep-the-exit-code
enforced_by: []
status: draft
---

## Rule

A job that a schedule starts, or that a person can start beside the schedule, takes a lock first. If
the lock is held, it says so and ends without an error.

- Prefer a lock that the system releases when the process dies, such as `flock` on Linux: `exec
  9>"$lock_file"; flock -n 9 || exit 0`. Do not check for a file and then create it, because two
  runs can both pass the check.
- A lock that is a file or a database row survives a crash. Store the time in it, and let the next
  run remove it once it is older than any real run. Treat a time in the future as expired too.
- A background process inherits a `flock` lock. Start it with `9>&-`, or it keeps the lock after the
  job has ended.

## Why

Sooner or later a run takes longer than the interval. Two runs then write the same state and do the
same work twice.

## Seen in practice

One job's lock file had a time far in the future, so it never expired and the job did not run again.
A second project's lock row stayed behind after a crash and had to be deleted by hand.

## Notes

The behavior of `flock` after a killed process and with a background process was tested in
extraction. The advice on `9>&-` is not in the sources.

## Further reading

- [flock(2)](https://man7.org/linux/man-pages/man2/flock.2.html): a child process shares the lock, which
  ends only when every copy of the descriptor is closed.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/docs/guides/ce-sweep.md#L174)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0002-lockfile-protection-mechanism.md
  locator: Context; Decision
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/ISSUES_AND_TECH_DECISIONS.md
  locator: State, locking, and persistence
  origin: unknown
  backed_by: incident
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/manual/ONE_OFF_BACKFILLS.md
  locator: Clear ETL lock (`stats.etl_running`)
  origin: unknown
  backed_by: incident
```

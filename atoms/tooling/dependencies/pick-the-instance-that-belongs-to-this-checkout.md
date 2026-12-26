---
number: 378
id: tooling/pick-the-instance-that-belongs-to-this-checkout
title: Pick the running instance that belongs to this checkout
kind: rule
summary: A script that reuses a running container or server picks the one bound to this checkout, and stops with a message when there are several or only others.
scope: universal
applies_to: []
tags: [docker, worktrees, scripts, concurrency]
params: {}
requires: []
conflicts: []
related:
  - tooling/run-commands-in-the-existing-dev-container
  - testing/concurrent-runs-share-no-writable-state
  - safety/check-other-sessions-before-resetting-shared-state
enforced_by: []
status: draft
---

## Rule

When a hook or helper script reuses something already running (a dev container, a server, a database)
rather than starting its own:

- Choose by what ties the instance to this checkout, such as the directory a container mounts. Never
  take the first match, or match by service name alone.
- With exactly one match, use it. With none at all, start a fresh one of your own, unless the
  project's rules forbid a new one; then stop and say that none is running.
- With more than one match, or with instances running that all belong to other checkouts, stop and
  say which ones were found. Do not guess.

## Why

Once a second worktree or a comparison server is running, "the app container" names more than one
thing. A script that picks one at random runs the linter, the tests or a migration against another
checkout's code, and then reports a pass or a failure that is about the wrong files.

## Seen in practice

The source's RuboCop hook lists the running app containers, reads which host folder each mounts at
the app path, and keeps the ones that mount this checkout. It strips the path prefix that Docker
Desktop on macOS adds. It runs in a single match, refuses if there are several, and refuses if
containers are running but none mounts this checkout. Only when no app container is running at all
does it start a one-off container.

## Notes

Added in review (2026-12-26), not in the source: the exception for projects that forbid a new instance, as
`tooling/run-commands-in-the-existing-dev-container` does.

## Further reading

- [Specify a project name](https://docs.docker.com/compose/how-tos/project-name/): Compose keeps copies
  of one environment apart by project name, for example one per branch.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/docs/guides/ce-polish.md#L54)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: bin/pre-commit-rubocop
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Pre-commit hooks, second paragraph
  origin: unknown
  backed_by: stated
```

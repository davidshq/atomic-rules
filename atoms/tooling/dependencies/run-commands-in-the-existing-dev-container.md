---
number: 385
id: tooling/run-commands-in-the-existing-dev-container
title: Run commands inside the existing dev container
kind: rule
summary: Run the project's commands with exec in the dev container that is already running; never start a throwaway container, not even as a fallback.
scope: stack
applies_to: [docker]
tags: [docker, dev-environment]
params:
  service: the dev server's service name
requires: []
conflicts: []
related:
  - workflow/leave-the-dev-server-running
  - tooling/shape-commands-to-match-the-allow-list
enforced_by: []
status: draft
---

## Rule

The project runs in Docker. Do not run its build, test or server commands on the host.

- Run them in the running dev container: `docker compose exec {{service}} <command>`.
- Never use `docker compose run`, or a wrapper script around it, for agent commands. It starts a new
  throwaway container each time, without whatever was installed in the running one.
- If the dev container is stopped, start or restart that container. A new container is never the
  fallback, not even when the running one is missing a dependency.
- If several containers could match (a second checkout, a comparison instance), confirm which one
  mounts this checkout before running anything in it.
- Do not pull images, rebuild images or rerun setup unless the task needs it. When an authorized
  update requires recreating the container, recreate only that service
  (`docker compose up -d --no-deps {{service}}`), so that its databases are not recreated with it.

## Why

A throwaway container starts from the image, so tools installed during the session are missing, and
it may attach to other volumes or databases. Each one also leaves debris. Working in the one running
container keeps the environment the user knows and can see.

## Further reading

- [docker compose exec](https://docs.docker.com/reference/cli/docker/compose/exec/): runs a command in a
  running container.
- [docker compose run](https://docs.docker.com/reference/cli/docker/compose/run/): starts a new container
  for each command.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: General Configuration / Execution, first bullet; Docker section
  origin: unknown
  backed_by: stated
```

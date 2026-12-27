---
number: 470
id: workflow/dont-change-dev-tooling-to-fit-agent-mistakes
title: Do not change the dev tooling to fit the agent's mistakes
kind: rule
summary: When the agent misuses a developer script or the container config, it fixes how it calls them; it does not edit the scripts or config to make its call work.
scope: universal
applies_to: []
tags: [dev-environment, scope]
params: {}
requires: []
conflicts: []
related:
  - tooling/run-commands-in-the-existing-dev-container
enforced_by: []
status: draft
---

## Rule

Do not change developer scripts, the container composition or other shared tooling to work around a
mistake in how you ran them. If a command fails because you used it wrongly, change your command.
Change the tooling only when it is the task, or when it is truly broken, and then say so as a
separate finding.

## Why

The scripts are what every developer uses. Bending them to suit one agent's wrong invocation breaks
the workflow for the people, hides the agent's mistake, and slips an unrequested change into the diff.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: General Configuration / Execution, startup sub-bullets
  origin: unknown
  backed_by: stated
```

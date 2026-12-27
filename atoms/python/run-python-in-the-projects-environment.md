---
number: 195
id: python/run-python-in-the-projects-environment
title: Run Python in the project's environment
kind: rule
summary: Run every Python command inside the project's virtual environment, and declare dependencies in pyproject.toml, never by installing into the system.
scope: stack
applies_to: [python]
tags: [dependencies, virtual-environment]
params: {}
requires: []
conflicts: []
related:
  - tooling/use-the-projects-package-manager
  - tooling/one-runtime-version-everywhere
  - tooling/run-the-installed-tool-not-a-bare-npx
enforced_by: []
status: draft
---

## Rule

Run Python, its tests and its tools inside the project's virtual environment: through the project's
runner (`uv run ...`) or the environment's own interpreter (`.venv/bin/python`). A bare `python` or
`pip` may be another one.

Add a dependency to `pyproject.toml` with the project's tool, so that the lockfile changes with it.
Do not `pip install` something to get past an import error, and do not start a second list in a
`requirements.txt`.

## Why

A command in the wrong environment fails on packages that are installed, or passes on ones the
project never declared. The second is worse: it works on this machine only.

## Variants

The source uses `uv` and rules out `pyenv`.

## Further reading

- [Python Packaging User Guide, pip and virtual
  environments](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/):
  recommends a virtual environment whenever third-party packages are used.
- [uv, managing dependencies](https://docs.astral.sh/uv/concepts/projects/dependencies/): `uv add` writes
  the dependency to `pyproject.toml`.

## In other rule sets

- [mitsuhiko/agent-stuff](../../research/3270--mitsuhiko--agent-stuff--2026-12-23.md)

## Sources

```yaml
- repo: o19s/hello-ltr
  commit: 39365b384377
  path: .cursorrules
  locator: first four bullets
  origin: user
  backed_by: stated
```

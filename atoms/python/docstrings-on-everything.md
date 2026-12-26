---
number: 193
id: python/docstrings-on-everything
title: Every Python definition gets a docstring
kind: rule
summary: Each module, class, function and method the agent writes or edits gets a docstring, including tests, nested helpers and private names.
scope: personal
applies_to: [python]
tags: [docstrings, lint]
params: {}
requires: []
conflicts: []
related:
  - python/ruff
enforced_by: []
status: draft
---

## Rule

Every Python module, class, function and method that you write or edit gets a docstring: tests, nested
helpers and names starting with `_` included. One line saying what it does is enough.

## Why

It keeps new code clean under a linter's missing-docstring checks, which otherwise flag every new
test and helper.

## Seen in practice

The editor's linter kept flagging missing module, class and function docstrings in newly written test
code.

## Notes

This is `personal`: many teams leave tests and obvious private helpers without docstrings on purpose,
and turn the linter's checks off for them.

## Further reading

- [PEP 257](https://peps.python.org/pep-0257/): asks for docstrings on modules and on public functions,
  classes and methods, which is less than this rule asks.
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html): argues against part of it. Test modules and test
  methods need no docstring, and one that only repeats the name should be left out.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/python-reviewer.md#L64) (part)
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/mcp-builder/reference/python_mcp_server.md#L278) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 21
  origin: user
  backed_by: incident
  date: 2026-12-09
```

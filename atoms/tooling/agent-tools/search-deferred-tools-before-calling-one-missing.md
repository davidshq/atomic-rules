---
number: 390
id: tooling/search-deferred-tools-before-calling-one-missing
title: Search the deferred tools before calling a tool missing
kind: rule
summary: A tool absent from the visible list may be deferred; search the tool catalog for it before reporting that it is unavailable.
scope: stack
applies_to: [claude-code]
tags: [tools, mcp]
params:
  tool_prefix: the name prefix of the tools the project expects
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

If the tools the task needs (`{{tool_prefix}}*`) do not appear among the tools you can call directly,
they may be deferred: listed by name only, to be loaded on demand. Search the tool catalog for them and
load them before concluding they are not there. An empty list of browser or computer tools is not proof
that the expected server is unavailable.

## Why

An agent that reports "the browser tool is not available" when it was one search away skips a
required check, or hands work back to the user, for no reason.

## Variants

The source expects `mcp__playwright__*`, and says to start with listing the browser's tabs once the
tools are loaded.

## Further reading

- [MCP](https://code.claude.com/docs/en/mcp): in Claude Code, tool search is on by default, so MCP tools
  are deferred and found on demand.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-brainstorm/references/synthesis-summary.md#L113)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: UI changes — screenshots via Playwright MCP, last paragraph
  origin: unknown
  backed_by: stated
```

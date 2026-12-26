---
number: 357
id: tooling/ask-in-chat-when-the-question-tool-is-missing
title: Ask in chat when the question tool is missing
kind: rule
summary: If the structured question tool is not in this agent's tools, ask in chat with numbered options; never use a browser tool to ask, or retry in a loop.
scope: universal
applies_to: []
tags: [questions, tools, fallback]
params: {}
requires: []
conflicts: []
related:
  - tooling/search-deferred-tools-before-calling-one-missing
  - workflow/timed-default-instead-of-a-blocking-question
enforced_by: []
status: draft
---

## Rule

- Use the structured question tool only when it is in your tool list.
- When it is missing or fails, ask in chat: a short question, or numbered options.
- Never drive a browser or another tool to put a workflow question to the user, and do not retry the
  question tool in a loop once it is clearly unavailable.

## Why

Skills and commands tell the agent to use the question tool, which not every agent has. Without a stated
fallback, the agent has to improvise one.

## Seen in practice

Agents without the tool improvised badly, including opening a browser page to ask.

## Further reading

- [Subagents](https://code.claude.com/docs/en/sub-agents): the question tool is among the tools that
  Claude Code does not give to a subagent.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/chat-prompts-when-ask-unavailable.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-07-20
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: chat-prompts-when-ask-unavailable entry
  origin: unknown
  backed_by: incident
```

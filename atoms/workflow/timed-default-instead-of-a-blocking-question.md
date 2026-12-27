---
number: 492
id: workflow/timed-default-instead-of-a-blocking-question
title: A timed default instead of a question that blocks
kind: rule
summary: For a routine choice with a safe default, ask in a plain message, name the default and a 60-second wait, then proceed.
scope: universal
applies_to: []
tags: [questions, autonomy]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When a routine choice has a safe default, do not use a question tool that waits without a limit. Ask
in a plain message that names the default and the wait: "Run it on A or B? I start it on A in 60
seconds unless you say otherwise", with what each cost last time. Wait with one timed command, then
take the default.

If the default then fails for a reason that is not the work's own (a service down, a branch not
pushed), do not switch to the other option by yourself when it is the costly one. Say what failed, ask,
and wait for the answer without a time limit.

## Why

A blocking question holds a long procedure for hours when the user has stepped away, over a choice
they would have waved through. A default with a short window keeps things moving and still lets them
steer. The costly fallback is different: taking it unasked spends hours of their machine.

## Further reading

- [Tools reference](https://code.claude.com/docs/en/tools-reference): Claude Code can also close an
  unanswered question itself after 60 seconds, 5 or 10 minutes, if the user turns that on.

## In other rule sets

- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-security/skills/claude-security/role.md#L72)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .claude/skills/release/SKILL.md
  locator: section 6, "First ask where the merge runs" and "When GitHub cannot be used"
  origin: user
  backed_by: stated
  date: 2026-12-20
```

---
number: 208
id: review/ask-whether-it-is-worth-doing
title: Ask whether it is worth doing
kind: procedure
summary: 'Give a pragmatic engineer''s verdict on a plan or a change: does it make sense, is it worth the time, and is there a simpler way.'
scope: universal
applies_to: []
tags: [scope, recommendations]
params: {}
requires: []
conflicts: []
related:
  - review/ask-for-premises-before-judging
  - code/yagni
  - workflow/weigh-build-refuse-wait-and-reuse-equally
  - review/rate-each-item-for-priority
  - review/role-played-review-panel
enforced_by: []
status: draft
---

## Steps

When the user asks for a pragmatic opinion on a plan, a document or a change, answer three
questions, in this order:

1. **Does it make sense?** Name the problem it solves and who has that problem. If you cannot find
   one, say so.
2. **Is it worth the time?** Weigh what it prevents or enables, and how likely that is, against the
   cost to build it and to keep it.
3. **Is there a better way?** Look for less: something that already exists, a smaller version, or
   doing nothing. Name the parts that serve a future nobody has asked for.

Start the reply with a verdict: do it, do a smaller version (say which), or do not do it. For a
finished change, say whether it makes the code better, worse or neither.

The question is not a request to change anything. Edit nothing until the user has decided.

## Why

An agent asked to build something builds it, and one asked to review something improves it. Neither
asks whether the thing should exist, so the question needs an occasion of its own.

## Notes

The sources are one or two sentences each. The order, the verdict and the last paragraph were added
here.

## Further reading

- [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html):
  be especially vigilant about over-engineering.

## In other rule sets

- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/extensions/assess/commands/speckit.assess.decide.md#L40)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-doc-review/references/personas/product-lens-reviewer.md#L44) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/pragmatic-engineer.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/get-pragmatic.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/code-review.md
  locator: '"Always give a pragmatic engineers opinion"'
  origin: user
  backed_by: stated
```

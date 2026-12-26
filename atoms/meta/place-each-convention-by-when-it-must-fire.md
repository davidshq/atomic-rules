---
number: 172
id: meta/place-each-convention-by-when-it-must-fire
title: Place each convention by when it must fire
kind: pattern
summary: Always-on rules only for what must fire before the agent acts; path-scoped rules for surfaces; skills for procedures; orientation goes in docs.
scope: universal
applies_to: []
tags: [rules, context-budget, organization, skills]
params: {}
requires: []
conflicts: []
related:
  - meta/topic-files-imported-by-the-root
  - meta/keep-a-rules-ledger
  - meta/enforce-a-rule-that-text-did-not-hold
enforced_by: []
status: draft
---

## Rule

Choose a convention's home by the moment it has to be in front of the agent:

| Kind | Home |
| --- | --- |
| Must fire before the agent acts: consent, safety, product identity | Always-on rule |
| Must be right when touching a kind of file | Rule scoped to those paths |
| Ordered steps for a named job | Skill |
| A map of where things live | Documentation, not a rule |

- Keep the always-on set small and say so in writing. An exception needs a stated reason, such as a
  failure that happens before any path-scoped rule could load.
- When steps for one occasion (a release, a merge into the main branch, a migration) move to a skill, keep
  one line in the root rules file: "When <occasion> starts, use the skill `<name>`". The skill opens by
  saying that it has the standing of the project's rules, that all of them still hold, and which of them
  matter most here, by name.
- Before adding a file, add a bullet to the rule that already owns the topic. A new file per incident
  is how a rule set grows past the point where anyone reads it.
- Do not delete a rule because it looks noisy: many exist because an agent did that exact thing once.

## Why

For a person, an unread document costs nothing. For an agent, an always-on rule competes with the task
on every turn, so filing everything as always-on taxes all work, while filing a consent rule under a
path means it never loads when needed. The steps of a release are needed a few times a month; in a skill
they cost nothing until then. The skill's opening reminder is there because an agent deep in a procedure
forgets the rules that were stated elsewhere.

## Notes

A tool that loads rules by description can differ from one that does not: in the source, two rules
meant to load on demand became always-on in the second tool after syncing, so the split saved nothing
there.

In a tool without skills, a command or a document the root file points to does the same job.

Merged in review (2026-12-22): `meta/occasion-procedures-live-in-a-skill` was folded into this atom.

## Further reading

- [Memory](https://code.claude.com/docs/en/memory): long files cost context and are followed less well;
  rules for part of the code should load only there.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0052-agent-rules-as-versioned-code.md
  locator: Decision, where a convention lives
  origin: unknown
  backed_by: stated
  date: 2026-08-15
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: trunk-is-origin-main and stay-in-the-primary-working-directory entries
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: 'working rule 7: "When a merge into main starts, use the skill release"'
  origin: user
  backed_by: stated
  date: 2026-12-06
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .claude/skills/release/SKILL.md
  locator: opening paragraphs
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/README.md
  locator: When to use rules, skills, agent mode, or commands
  origin: unknown
  backed_by: stated
```

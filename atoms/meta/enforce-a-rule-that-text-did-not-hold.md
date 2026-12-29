---
number: 163
id: meta/enforce-a-rule-that-text-did-not-hold
title: Enforce by a check what a program can check
kind: pattern
summary: Write a check (lint rule, hook), not a rule, for what a program can judge without knowing intent, and for a rule that text did not hold; name it in the rule.
scope: universal
applies_to: []
tags: [hooks, enforcement, rules, gates, lint, conventions]
params: {}
requires: []
conflicts: []
related:
  - meta/guard-messages-say-what-to-do-instead
  - meta/guard-tests-and-limits
  - git/read-only-clone-hook
  - tooling/lint-ratchet
  - code/reuse-existing-helpers
  - meta/human-guides-own-conventions
enforced_by: []
status: draft
---

## Rule

Decide by what a check would need to know:

- **Invariant:** checkable from code, config or the live system without knowing what anyone intended.
  Write a mechanical check, not a rule. Then write the case that makes it fail and watch it fail. Derive
  the check's data from the artifact it governs, and prefer the live system's state to scanning source
  text.
- **Judgment:** the check would need to know what the user wanted (did they ask for this commit, may this
  control go). Keep a short rule; a check here is noise.

When the agent has broken a written rule more than once, stop rewording the rule. If its breach is costly
and a program can recognize its trigger, add a check that refuses the action or asks the user: a pre-tool
hook, a permission, a CI step.

When a convention can be checked from the code's syntax, make the check a lint rule in the repo, one
convention per rule. Use the linter's built-in restrictions (a banned import, a banned global) before writing
code, and have the message name what to use instead.

Once a check covers a rule, cut the part it covers down to one line that names the check and says what it
does: "**Enforced by a hook** (`<path>`, <date>)". Do not keep both the full text and the check.

A check must actually run, in a hook or CI. An unreachable one is worse than none, because it looks like
coverage, and one that raises false alarms teaches people to bypass it.

Layers can stack, each covering the last one's hole: a rule targets judgment, a permission deny targets
the tool call, and a git hook targets history. A deny on the edit tools blocks an edit but not a shell
redirect; a commit hook catches what slips through.

## Why

A rule in text depends on the agent recalling it at the right moment, and the moments it matters most
are the ones where attention is elsewhere. A check does not forget. The note in the rule tells the
agent that a refusal it meets is the rule at work, not a fault. A check also leaves the prompt, which
saves context. A message that names the replacement turns the error into the fix.

## Seen in practice

A rule in context all session did not stop fifteen edits on the wrong machine, so a deny on the edit tools
and a commit hook were layered under it.

A project's hook was added after the agent staged files against the rule and deleted tracked files
where a rename was asked for.

A third source routes all HTTP through a small set of JSON helpers, one per verb. One custom rule reports
a `method` option passed to a verb helper. The linter's built-in banned-globals rule stops a call to
the raw `fetch` outside the API folder, with a message naming the helpers. The developer guide's
section says that the linter enforces its first two bullets.

## Variants

One project keeps all database calls in one API folder by banning the client import elsewhere with the
linter's restricted-imports rule.

The same project bans an inline error-message idiom with the linter's restricted-syntax rule and an AST
selector, and the message names the helper that maps database and network errors to user-facing text.

Two other projects use the restricted-syntax rule the same way: one bans SQL built from template
literals in its controllers, the other bans deprecated event types and casts to `never` in its
mocks.

## Notes

Some rules read like judgment and are invariants in disguise: "every behavior change has a test" can be
approximated by a diff-shape check (a change to the API folder that touches no test). A second source
names that rule as its most often violated, because it was filed as discipline only.

A check is code: a second source's first security-hygiene regex shipped unable to match the functions it
was written for, because it had never rejected anything.

Merged in review (2026-12-22): `meta/gate-invariants-keep-judgment-in-prose` was folded into this atom.

Merged in review (2026-12-27): `tooling/conventions-as-lint-rules` was folded into this atom.

## Further reading

- [Hooks guide](https://code.claude.com/docs/en/hooks-guide): a hook always runs, rather than relying on
  the model to choose to.
- [no-restricted-syntax](https://eslint.org/docs/latest/rules/no-restricted-syntax): bans chosen syntax
  by configuration, without a rule of its own.
- [Custom rules](https://eslint.org/docs/latest/extend/custom-rules): how to write one for ESLint.

## In other rule sets

- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-project-context/references/best-practices.md#L33):
  "Belongs in a formatter, linter, `.pre-commit-config.yaml`, hook, or CI check"
- [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/learn-taste/SKILL.md#L18): "A check beats a sentence."
- [EveryInc/compound-engineering-plugin](../../research/26547--EveryInc--compound-engineering-plugin--2026-12-23.md): "A check is better than a sentence"
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/docs/engineering/retro.md#L29): "because a check can fail and a sentence in a standards file can't"
- [obra/superpowers](../../research/342894--obra--superpowers--2026-12-23.md): "Automate a rule that a pattern can check"
- [shanraisshan/claude-code-best-practice](../../research/75431--shanraisshan--claude-code-best-practice--2026-12-23.md):
  "Use a setting, not a sentence, for what must always hold"

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/hooks/README.md
  locator: 'first paragraph: "It exists because rule text was not followed"'
  origin: unknown
  backed_by: incident
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: human rule 1 and working rule 5, "Enforced by a hook"
  origin: unknown
  backed_by: stated
  date: 2026-10-31
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: edit-in-the-vm-not-the-host entry, why three layers
  origin: unknown
  backed_by: incident
  date: 2026-09-02
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0052-agent-rules-as-versioned-code.md
  locator: Decision, when it should be a gate, a rule, or neither; Consequences
  origin: unknown
  backed_by: stated
  date: 2026-08-15
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: scripts/eslint/json_helpers.mjs
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: eslint.config.mjs
  locator: the `quepid-http` block
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Stimulus HTTP conventions, opening line
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/supabase-patterns.mdc
  locator: first sentence
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: app/eslint.config.js
  locator: no-restricted-syntax block
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: eslint.config.js
  locator: no-restricted-syntax blocks
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: eslint.config.js
  locator: no-restricted-syntax block
  origin: unknown
  backed_by: stated
```

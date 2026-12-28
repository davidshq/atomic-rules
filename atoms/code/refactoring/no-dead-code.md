---
number: 55
id: code/no-dead-code
title: 'Leave no dead code: delete what your change leaves unused'
kind: rule
summary: When a change removes the last use of a module, service or event, delete it in that change, with its tests and unpaired events; ask before deleting a file.
scope: universal
applies_to: []
tags: [dead-code, refactoring]
params: {}
requires: []
conflicts: []
related:
  - git/user-owns-the-index
  - git/rename-tracked-files-with-git-mv
enforced_by: []
status: draft
---

## Rule

When a change removes the last caller of a module, service or event, delete it in the same change:
the module itself, its tests, and any emitter with no listener or listener with no emitter that is
left behind. Do not leave unreachable code for later.

Before you delete a file, ask the user to confirm: name each file, say why it is dead, and wait for a yes.
Dead code inside a file that stays needs no separate yes.

Before deciding that nothing calls it, also search for references by name: in strings, configuration,
templates, routes and dependency-injection registrations. Code that callers outside the repo may use,
such as a published package's exports or a public endpoint, is not dead just because the repo stops
calling it. Deprecate it instead, or ask.

## Why

Unreachable code keeps its tests passing and its name turning up in searches, so it looks alive. The
moment its last caller goes is the only moment someone knows for sure that it is dead.

## Notes

Added in review (2026-12-21), not in the source: the search for references by name, and the exception
for code that callers outside the repo may use.

Added in review (2026-12-27), not in the source: the user confirms before a file is deleted.

## Further reading

- [Dead code](https://refactoring.guru/smells/dead-code): why unused code collects, and how to remove
  it.

## In other rule sets

- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/references/simplify.md#L7): "Remove dead code and leftovers from earlier attempts."
- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail-review/SKILL.md#L49): "dead code, unused options, speculative features"
- [KentBeck/BPlusTree3](../../../research/415--KentBeck--BPlusTree3--2026-12-23.md): "Remove dead code at once"
- [multica-ai/andrej-karpathy-skills](../../../research/242874--multica-ai--andrej-karpathy-skills--2026-12-23.md): "Remove what your change orphaned"
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md#L243) (part): "Ask before deleting"
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/refactor-cleaner.md#L19) (part): "identify and remove dead code, duplicates, and unused exports"
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/distill.md#L81) (part): "Dead CSS, unused components, orphaned files"

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: JavaScript, third bullet
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 43
  origin: unknown
  backed_by: incident
```

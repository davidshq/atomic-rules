# anthropics/skills

- repo: https://github.com/anthropics/skills
- stars: 211,291 (2026-12-23)
- commit read: `719bc4d77075` (2026-12-22)
- license: each skill has its own. The README calls them Apache 2.0; check the `LICENSE.txt` beside a skill
  before copying from it.
- read: `skill-creator` and `frontend-design` in full, most of `discernment-nudge`, and the README. Not
  read: the document, art, MCP and API skills, which are about producing one kind of output.

## What it is

The model vendor's own examples of the skill format: 19 skills, mostly for making things (Word files,
slides, art, web pages). It is not a set of rules for working on code. `skill-creator` is the part that
matters here.

## Overlap with our atoms

Little. The overlap is in how instructions are kept, not in what they say.

| Theirs | Ours |
|---|---|
| Explain why instead of writing MUST in capitals | every atom has a `## Why` |
| Load detail only when needed | [place each convention by when it must fire](../atoms/meta/place-each-convention-by-when-it-must-fire.md) |
| Name what a control does, in the user's words | [one word per concept](../atoms/code/design/one-word-per-concept.md) |
| Take screenshots and criticize them | [critique the design of a visible change](../atoms/web/interface/critique-the-design-of-a-visible-change.md) |

## Where it differs

- **Skills are treated as software with tests.** Each has example prompts, a run with and without the skill,
  a grading step and a comparison between versions.
- **It argues against rigid wording.** `skill-creator` calls ALWAYS and NEVER in capitals a warning sign.
  Superpowers does the opposite and says that its tests support that. The two were probably tuned on
  different failures; see point 2 in [obra/superpowers](342894--obra--superpowers--2026-12-23.md).

## What we might learn

1. **A baseline run.** The same prompt with the skill and without it, started together. If both do equally
   well, the skill adds nothing. For a changed skill, the baseline is the old version.
2. **Test whether a skill is picked up at all.** About twenty realistic requests, half of which should
   trigger it and half of which are near misses. We [check that the rules
   load](../atoms/meta/check-that-the-rules-load.md), which is not the same as being chosen. Our three
   skills have never been tested this way.
3. **Notice assertions that always pass.** A check that passes with and without the skill measures nothing.
   It is the same idea as [prove a new check can fail](../atoms/testing/writing-tests/prove-a-new-check-can-fail.md),
   applied to instructions.
4. **Repeated work is a script.** If each test run writes the same helper, put the helper in the skill.
5. **Known signs of generated design.** `frontend-design` lists the looks that models fall back on. See
   [pbakaus/impeccable](130167--pbakaus--impeccable--2026-12-23.md), which goes further.

## What not to take

- Descriptions made "a little pushy" so that a skill triggers more. It helps one skill at the cost of every
  other one, and each word of a description is loaded in every session.
- The parallel subagent runs as a default. The same comparison can be done one run at a time.

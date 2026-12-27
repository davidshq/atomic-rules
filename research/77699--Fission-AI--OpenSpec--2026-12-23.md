# Fission-AI/OpenSpec

- repo: https://github.com/Fission-AI/OpenSpec
- stars: 77,699 (2026-12-23)
- commit read: `cbd4eddfba99` (2026-12-22)
- license: MIT
- read: the start of `README.md` and `AGENTS.md`, and the skill `openspec-verify-change`. Not read: the
  other skills in full, and the program.

## What it is

A command-line tool and a set of skills for working from specs. A change starts as a proposal, is applied,
verified and then archived. The lasting specs are updated from "delta" files that list which requirements
were added, modified or removed.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| The whole method | [use OpenSpec for significant work](../atoms/workflow/use-openspec-for-significant-work.md) |
| Project rules go into the tool's config | [the planning tool's config carries artifact rules](../atoms/meta/planning-tool-config-carries-artifact-rules.md) |
| A proposal lists what it leaves out | [proposals state their non-goals](../atoms/workflow/proposals-state-their-non-goals.md) |
| Finished changes move to an archive | [completed work moves to the archive](../atoms/docs/completed-work-moves-to-the-archive.md) |

## Where it differs

- **We already recommend it.** Our atom says when to use it; this repo says how. The two do not compete.
- **Lighter than [Spec Kit](156696--github--spec-kit--2026-12-23.md).** The spec of a change describes
  only the difference, not the whole system.
- **Specs outlive the change.** Ours covers plans and decisions, and says little about a lasting description
  of behavior.

## What we might learn

1. **A verify pass before archiving.** It compares the code with the spec on three points: is everything
   there, does it do what was asked, and does it follow the design. [Finish the
   batch](../atoms/workflow/finish-the-batch-not-a-slice.md) covers only the acceptance checks.
2. **"Not applicable" is not "not verified".** Each check that did not happen is put in one of the two, with
   the reason. It is a small wording rule that would suit every checking atom.
3. **A skill that backs off.** One that loads by itself does nothing, without a message, in a project that
   does not use the tool, and never creates the tool's folder as a side effect.
4. **Scenarios as when and then.** Each requirement carries at least one, which gives a test its name and
   its case.

## What not to take

- The length. The skills run from 1,000 to 3,500 words, and much of the text repeats between them.

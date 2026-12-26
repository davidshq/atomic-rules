# EveryInc/compound-engineering-plugin

- repo: https://github.com/EveryInc/compound-engineering-plugin
- stars: 26,547 (2026-12-23)
- commit read: `1d2fa0359d54` (2026-12-23)
- license: MIT
- author: Kieran Klaassen and the team at Every, who made the term "compound engineering" known
- read: the first part of `AGENTS.md`, of `ce-compound` with its reference on forms, of `ce-code-review`,
  `ce-debug` and `ce-retune`. Not read: the other skills.

## What it is

A plugin built on one idea: each piece of work should make the next one easier. Plan, work, review, and then
record what was learned where it will stop the same mistake.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Record what a session taught | [record the lessons of a session](../atoms/docs/record-the-lessons-of-a-session.md), [keep a lessons file](../atoms/docs/keep-a-lessons-file.md) |
| A check is better than a sentence | [enforce a rule that text did not hold](../atoms/meta/enforce-a-rule-that-text-did-not-hold.md) |
| See a new check fail on the defect | [prove a new check can fail](../atoms/testing/writing-tests/prove-a-new-check-can-fail.md) |
| Three failed fixes, then ask why | [two fix rounds, then rethink](../atoms/workflow/two-fix-rounds-then-rethink.md), [write up a hard problem](../atoms/docs/write-up-a-hard-problem-while-solving-it.md) |

## Where it differs

- **The same goal, on another scale.** They improve one project from its own history. We collect what many
  projects learned. The two fit together: their loop produces what we would harvest.
- **It captures by itself.** After solving a problem the agent writes the learning. Ours picks a few at the
  end, and the user reviews them.

## What we might learn

1. **The cheapest form that stops the repeat.** A lesson becomes a check if one is possible, else a
   standard, else a note. We have the pieces in three atoms, but not the order of choice in one place.
2. **A bar for writing anything.** Would a future engineer make this mistake without the record? If not,
   write nothing. It is the best filter we saw for a file of lessons.
3. **A lesson that comes back has failed as a note.** It moves up to a stronger form and is not written
   again in bolder words.
4. **Know the noise before measuring.** `ce-retune` runs two identical copies of a skill to see how far
   results differ by chance, and fixes the bar before any change. We would need this to test atoms.
5. **One proposes cuts, another defends.** Text is removed only if the defense fails.

## What not to take

- Shipping without the user, and the many subagents per review.

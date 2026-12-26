# kentcdodds/kcd-skills

- repo: https://github.com/kentcdodds/kcd-skills
- stars: 93 (2026-12-23)
- commit read: `b970f8e8c325` (2026-12-22)
- license: MIT
- author: Kent C. Dodds, author of Testing Library and Epic React
- read: `autopilot` nearly in full and the first part of the other skills.
- note: few stars, and here only for its author.

## What it is

A handful of skills. The main one, `autopilot`, judges how ready a repo is for agents to work in it alone,
on a ladder of 13 rungs, and proposes the next step.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| One command that checks what CI checks | [one definition of what gets checked](../atoms/tooling/lint-and-gates/one-definition-of-what-gets-checked.md) |
| Decisions are written down, with the refused ones | [keep a dated decision log](../atoms/docs/keep-a-dated-decision-log.md), [keep a not-doing list](../atoms/docs/keep-a-not-doing-list.md) |
| A summary is made from the diff, not from memory | [read the diff before describing it](../atoms/git/read-the-diff-before-describing-it.md) |
| Problems on the way are filed | [file the issue yourself](../atoms/workflow/file-the-issue-yourself-after-a-duplicate-search.md) |

## Where it differs

- **It improves the repo, not the agent.** Tests, logs, flags and restore plans come before more freedom.
  Ours mostly tell the agent what to do.
- **An order.** Each rung has a "done when". Ours is a library without a sequence.

## What we might learn

1. **Can it be undone?** Each decision is marked as a one-way or a two-way door. The agent takes the second
   kind itself and brings the first to the user. It would sharpen every atom about when to ask, and we have
   none that uses it.
2. **A log of friction.** Small obstacles, such as a slow command or an unclear error, are noted with their
   cost and how to see them again. Agents work around these and never mention them.
3. **An audit of readiness, with evidence.** It could be the way into this library: look at a repo, then
   name the atoms that it lacks.
4. **"Revisit if" on a refusal.** Each "no" names what would reopen it.
5. **The recommended fix and the right fix.** If they differ, both are shown, with the effort.

## What not to take

- The upper rungs, where low-risk changes merge by themselves.
- The parts tied to the author's own product.

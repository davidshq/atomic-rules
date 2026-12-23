# multica-ai/andrej-karpathy-skills

- repo: https://github.com/multica-ai/andrej-karpathy-skills (was `forrestchang/andrej-karpathy-skills`)
- stars: 242,874 (2026-12-23)
- commit read: `2c606141936f` (2026-04-20)
- license: MIT according to its README and skill file; the repo has no license file
- read: `CLAUDE.md` in full, and part of `EXAMPLES.md`

## What it is

One rules file of about 65 lines with four rules: think before coding, simplicity first, surgical changes,
and goal-driven execution. It was derived from remarks by Andrej Karpathy; it is not Karpathy's own repo. It
is the most popular always-on rules file found in this research, and it has not changed since April.

## Overlap with our atoms

The overlap is almost complete.

| Theirs | Ours |
|---|---|
| Minimum code, nothing speculative | [build the smallest thing](../atoms/code/build-the-smallest-thing-that-meets-the-request.md) |
| Touch only what you must | [keep diffs small](../atoms/writing/smallest-diff-no-churn.md) |
| Match the existing style | [style from config, then guidelines, then code](../atoms/code/style-from-config-then-guidelines-then-code.md) |
| Remove what your change orphaned | [delete what loses its last caller](../atoms/code/delete-what-loses-its-last-caller.md) |
| Ask when there are several readings | [ask when a request leaves a product choice open](../atoms/workflow/ask-when-a-request-leaves-a-product-choice-open.md) |
| Turn "fix the bug" into a failing test | [a fix lands with a test that fails without it](../atoms/testing/a-fix-lands-with-a-test-that-fails-without-it.md) |

## Where it differs

- **Size.** Four rules against 515. A person can read it in a minute and adopt it with one copy.
- **No reasons and no sources**, but a separate file of wrong and right examples in code.
- **It names its cost.** The first lines say that it favors caution over speed, and that trivial tasks need
  judgment. Its last line says how to tell that it works: smaller diffs, fewer rewrites, questions before
  the work and not after.

## What we might learn

1. **People want a small default.** [START-HERE.md](../START-HERE.md) lists 25 atoms and 5 matters of taste,
   and still asks the reader to choose and to fill in a manifest. A starter set of five or six atoms, ready
   to copy, would serve the reader who wants this file. The table above is nearly that set.
2. **State assumptions before building.** Not only ask when a choice is open, but list what was assumed, so
   that the user can correct it. We have this for verdicts ([ask for
   premises](../atoms/review/ask-for-premises-before-judging.md)), not for building.
3. **A sign that it works.** One line per atom on what an adopter should see change would help them decide
   later whether to keep it.
4. **One test for a diff:** every changed line traces to the request. It is a sharper wording than ours in
   `smallest-diff-no-churn`.

## What not to take

- "No error handling for impossible scenarios", by itself. Agents misjudge what is impossible. Our atom adds
  the other half: do guard against what can realistically happen or would do serious harm.

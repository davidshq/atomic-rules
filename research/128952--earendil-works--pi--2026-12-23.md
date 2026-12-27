# earendil-works/pi

- repo: https://github.com/earendil-works/pi
- stars: 128,952 (2026-12-23)
- commit read: `2792f4750026` (2026-12-23)
- license: MIT
- author: Mario Zechner, author of libGDX, now working on it with Armin Ronacher
- read: `AGENTS.md`, in full. Nothing else in the repo.
- note: the stars are for the product, a coding agent. Only its rules file is compared here.

## What it is

The rules for agents that work on the Pi coding agent itself. It is long, exact and direct, and clearly
written from experience with many agents in one checkout.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Several sessions share one folder: no stash, no reset | [never discard changes you did not make](../atoms/safety/never-discard-changes-you-did-not-make.md), [files may change while you work](../atoms/workflow/files-may-change-while-you-work.md) |
| Tell variants apart by a tag | [one tag field tells variants apart](../atoms/typescript/discriminated-unions.md) |
| No `any` | [no any in TypeScript](../atoms/typescript/no-any-in-typescript.md) |
| Check data where it enters | [validate data where it enters](../atoms/code/input-and-config/validate-at-the-boundary.md) |
| Wait for the effect, not for seconds | [wait on state and freeze the clock](../atoms/testing/writing-tests/wait-on-state-and-freeze-the-clock.md) |

## Where it differs

- **The nearest to our atoms in content.** Many lines could stand as atoms, but they have no reason, no
  source and no way to take only one.
- **Staging is allowed**, by naming each path. Ours leaves the index [to the
  user](../atoms/git/user-owns-the-index.md).

## What we might learn

1. **Install scripts are off, and a lockfile is reviewed as code.** Versions are exact, packages install
   without running their scripts, and a commit of the lockfile is refused unless it was meant. We have no
   atom on install scripts, a common way in for an attack.
2. **No checks for what the types already promise.** Agents fill code with such guards. Validation belongs
   at the border only. It is the missing half of our atom on validation.
3. **Answer the question before editing.** A question is not a request for a change. When given feedback,
   say first whether you agree.
4. **Review a pull request without switching the branch**, because someone else may be working there.
5. **Look at the sibling implementations.** A fix to one of several similar parts is checked against the
   others.

## What not to take

- One long file for everything. Our rule is [to load each part when it is
  needed](../atoms/meta/place-each-convention-by-when-it-must-fire.md).

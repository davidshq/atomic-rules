# JuliusBrussee/caveman

- repo: https://github.com/JuliusBrussee/caveman
- stars: 128,438 (2026-12-23)
- commit read: `95227c7c981a` (2026-12-22)
- license: Apache-2.0, with some parts under MIT; see its `LICENSING.md`
- read: the skills `caveman`, `verify-and-stop`, `surgical-patch`, `safe-refactor`, `investigate-first`,
  `lean-build` and `caveman-review` in full; most of `caveman-learn` and `caveman-compress`; parts of the
  README and `AGENTS.md`. Not read: the proxy, memory and routing code, which make up most of the repo.

## What it is

It began as a skill that makes an agent answer in few words, and has grown into a set of tools for lowering
token cost. Small task skills of about 100 words each came along with it.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| One idea per sentence, short words, answer first | [write plainly and specifically](../atoms/writing/write-plainly-and-specifically.md) |
| Fix at the narrowest responsible layer | [fix the fault, not the mechanism around it](../atoms/code/diagnosis/fix-the-fault-not-the-mechanism.md) |
| Refactors keep features out | [refactors ship as their own changes](../atoms/code/refactoring/refactors-ship-as-their-own-changes.md) |
| Hooks never block a session | [a monitoring hook never blocks the session](../atoms/tooling/agent-tools/a-monitoring-hook-never-blocks-the-session.md) |
| No private details or local paths in the repo | [nothing private in the repo](../atoms/safety/nothing-private-in-the-repo.md) |
| Edit sources, never mirrors | [never hand-edit generated files](../atoms/docs/never-hand-edit-generated-files.md) |

## Where it differs

- **It treats length as a cost**, both of answers and of rules files. We have no atom on either.
- **It lists when its own rule stops**: security warnings, actions that cannot be undone, steps whose order
  matters, a confused user, and anything saved outside the chat.

## What the evidence says

- The paper it cites ([arXiv 2606.24083](https://arxiv.org/abs/2606.24083)) says that terse output lowers
  cost by about 1.4 to 2.4 times on most models. It also found that **compressing the input** made answers
  worse and cost higher.
- Its README cites a JetBrains test with 86 tasks: no measurable loss of quality and 8.5% fewer output
  tokens. The page refused our request, so this is **unchecked**.
- Its own table says that the voice is only 3% shorter than the instruction "Answer concisely."

## What we might learn

1. **State the exceptions in the rule.** A list of when to stop following it is worth more than a softer
   wording.
2. **Rules files have a running cost.** This repo loads about 4,100 words of rules at the start of a
   session. The [census of 22,854 repos](https://arxiv.org/html/2610.31715v2) found a median of 818 words.
   adopt-atoms could print the size of what it renders.
3. **A stop condition.** `verify-and-stop` ends the moment the acceptance proof is complete. Agents keep
   polishing after the work is done, and no atom of ours says when to stop.
4. **Numbers are real.** Each published figure comes from a recorded run, losing rows stay visible, and
   nothing is rounded up. It is a strong form of [never overwrite
   evidence](../atoms/testing/browser/never-overwrite-evidence.md).

## What not to take

- The voice as a default. It is `personal`, and three words saved are not worth a sentence read twice.
- Compressing rules files into fragments (`caveman-compress`). The paper that it cites found that compressed
  input hurts. Cutting whole sentences that do nothing is the better way to save.

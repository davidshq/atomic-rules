# unclebob/swarm-forge

- repo: https://github.com/unclebob/swarm-forge
- stars: 4,134 (2026-12-23)
- commit read: `f4f5fbcae0de` (2026-09-04)
- license: none stated
- author: Robert C. Martin, author of Clean Code
- read: the start of `README.md`, the constitution with its articles on engineering and workflow, and the
  start of the article on handoffs. Not read: the prompts of the single roles, and the scripts.

## What it is

A frame that runs several agents side by side, each with a role and its own worktree. They pass work on
through files. A "constitution" holds the rules for all of them.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Mutation testing finds weak tests | [fix only mutants that show a real gap](../atoms/testing/mutation/fix-only-mutants-that-show-a-real-gap.md), [run it incrementally](../atoms/testing/mutation/mutation-testing-runs-incrementally.md) |
| Generated manifests are not edited | [never edit generated files by hand](../atoms/docs/never-hand-edit-generated-files.md) |
| One worktree for each agent | [one writable checkout per branch](../atoms/safety/one-writable-checkout-per-branch.md) |
| Heavy tools run one at a time, with few workers | [cap the memory of risky runs](../atoms/safety/cap-the-memory-of-risky-runs.md) |
| Test at the right place | [test at the layer that can see the behavior](../atoms/testing/writing-tests/test-at-the-layer-that-can-see-the-behavior.md) |

## Where it differs

- **Measures as gates.** Complexity against coverage, duplication and mutation scores decide whether work
  passes. We have most of these as options.
- **Many agents by design.** It exists to run a swarm; ours start from one session.

## What we might learn

1. **Do not imitate the tool.** If a measuring tool is missing or slow, an agent may write its own small
   script that gives a similar number. This forbids it. We have nothing on it, and it is a believable
   failure.
2. **Do not split to please a number.** A module with one job stays whole, even when the count of lines or
   mutants is high.
3. **Keep what cannot be tested thin.** Code near input and output holds no decision of the domain. The
   testable part makes the decision and hands it over.
4. **Exact fields come from a helper.** A script fills in the commit in a handoff, because agents mistype
   such values.
5. **No tests on the wording of prompts.** [BMAD](57262--bmad-code-org--BMAD-METHOD--2026-12-23.md)
   says the same.

## What not to take

- Always the newest version of each tool. It opposes [one version
  everywhere](../atoms/tooling/dependencies/one-runtime-version-everywhere.md).
- Any of its text. No license is stated, so only the ideas can be used.

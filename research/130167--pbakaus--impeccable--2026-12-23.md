# pbakaus/impeccable

- repo: https://github.com/pbakaus/impeccable
- stars: 130,167 (2026-12-23)
- commit read: `3c761b60f7ef` (2026-12-23)
- license: Apache-2.0
- read: the main skill and `craft-floor` in full; most of `audit`; parts of the README and `AGENTS.md`. Not
  read: the other command references and the detector's code.

## What it is

A design vocabulary for agents: 24 commands such as `critique`, `audit`, `quieter`, `distill` and `harden`,
each with its own playbook, plus a program with 63 fixed rules that finds signs of generic design without a
model.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| `audit`: contrast, keyboard, headings, labels | [new UI meets WCAG AA](../atoms/web/accessibility/new-ui-meets-wcag-aa.md), [axe check in tests](../atoms/testing/browser/axe-check-in-component-and-page-tests.md), [headings do not skip levels](../atoms/web/accessibility/headings-do-not-skip-levels.md) |
| Audit writes a report and fixes nothing | [a review request means report and stop](../atoms/review/a-review-request-means-report-and-stop.md) |
| `DESIGN.md` records the existing look | [design tokens, not literals](../atoms/web/css/design-tokens-not-literals.md) |
| Refining keeps behavior; only a redesign replaces it | [preserve behavior unless authorized](../atoms/workflow/preserve-behavior-unless-authorized.md) |
| One source folder, 20 or so generated copies | [generate tool copies from one canonical tree](../atoms/meta/generate-tool-copies-from-one-canonical-tree.md) |

## Where it differs

- **A checker beside the text.** What a program can find is left to the program, and the text holds what
  needs judgment. We [state that principle](../atoms/meta/enforce-a-rule-that-text-did-not-hold.md); this
  repo has carried it further than we have, since only 36 of our atoms are guards.
- **Defaults and bans are kept apart.** Most entries on its "refuse" list may be used if the brief asks for
  them. A few are marked as bans that no brief can lift.

## What we might learn

1. **Mark which rules may bend.** Our atoms do not say whether a user's request overrides them. One word per
   atom, or a line in the rendered header, would tell an agent what to do when a request and a rule collide.
2. **Judge by the kind of page.** A page that persuades, one where people work, one to read and one to
   experience need different things. Our `web` atoms rarely say which kind of page they are for.
3. **The brief wins.** An agent that turns a clear request toward its own taste has failed, even if the
   result looks better. A general rule, not only for design.
4. **Say what produced the evidence.** An emulated phone, a synthesized touch or a real device are different
   proofs. It would fit [record only the coverage actually
   run](../atoms/testing/manual/record-only-the-coverage-actually-run.md).
5. **Test that the skill's set-up steps really happen.** It has an optional suite that runs models against
   its own instructions.

## What not to take

- The visual rules themselves (radii, letter spacing, no side bars). They are considered, but they are
  taste, and they change as fast as fashion does. If the owner wants some, they are `personal`.
- The account, version and update machinery in the skill text. It serves a product.

# steipete/agent-scripts

- repo: https://github.com/steipete/agent-scripts
- stars: 7,740 (2026-12-23)
- commit read: `f96095604b87` (2026-12-22)
- license: MIT
- author: Peter Steinberger, founder of PSPDFKit and author of OpenClaw
- read: `AGENTS.MD` (first 170 lines), the skill `skill-cleaner` in full and the start of
  `project-structure`. Not read: the other skills and the scripts.

## What it is

The rules file and tools that one very active developer shares between all their projects. The rules are
short, dense and personal, and many carry the date of the incident that caused them.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| No credit to an agent | [no agent attribution](../atoms/git/no-agent-attribution.md) |
| Unknown changes belong to another agent | [never discard changes you did not make](../atoms/safety/never-discard-changes-you-did-not-make.md), [files may change while you work](../atoms/workflow/files-may-change-while-you-work.md) |
| Look at the health of a dependency first | [check maintenance before adding a dependency](../atoms/sourcing/check-maintenance-before-adding-a-dependency.md) |
| A limit on parallel calls to GitHub, after an incident | [one rate budget for all callers](../atoms/code/one-rate-budget-for-all-callers.md) |
| One set of rules for many repos | [share rules between repos from one source](../atoms/meta/share-rules-between-repos-from-one-source.md) |

## Where it differs

- **The nearest to ours in origin.** Rules come from incidents, with dates. But they are written for one
  person, and nobody else could adopt the file as it is.
- **Much more freedom.** Some phrases permit a commit and a push. Ours ask [each
  time](../atoms/git/commit-only-on-an-explicit-request.md).

## What we might learn

1. **Compatibility needs a named contract.** By default the old path is deleted. It stays only if someone
   can name who depends on it. Agents keep old code "to be safe", and we have only [delete what loses its
   last caller](../atoms/code/delete-what-loses-its-last-caller.md).
2. **Words with a fixed meaning.** "Fix CI" is defined as permission to commit and push until it is green. A
   project that wants fewer questions could define its own list, and stay clear about [what a yes
   covers](../atoms/safety/a-yes-covers-one-action.md).
3. **Find dead weight in the logs.** `skill-cleaner` measures how much space the descriptions take, finds
   duplicates, and lists skills that no session used.
4. **Look at proof before sharing it.** Screenshots use made-up data and are checked for private details
   before upload.
5. **Keep human co-authors** when removing the credit to agents. Our atom could say this in one line.

## What not to take

- Standing permission to push or release.
- Details of the author's own machines, in a public file. See [nothing private in the
  repo](../atoms/safety/nothing-private-in-the-repo.md).

# bmad-code-org/BMAD-METHOD

- repo: https://github.com/bmad-code-org/BMAD-METHOD
- stars: 57,262 (2026-12-23)
- commit read: `2047f07bc848` (2026-12-22)
- license: MIT, by its LICENSE file; GitHub does not recognize it
- read: the start of `README.md` and `AGENTS.md`, and most of its guide to writing skills with the ten tests
  in `canon.md`. The workflow skills were not read.

## What it is

A method in which agents play the roles of a team, such as analyst, architect and developer, and guide the
user from an idea to code. Version 7 adjusts the amount of process to the size of the change.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| No credit to a tool or a model | [no agent attribution](../atoms/git/no-agent-attribution.md) |
| Write the action, not the story behind it | [state the rule, not the incident](../atoms/meta/state-the-rule-not-the-incident.md) |
| Requirements before code | [ask when a product choice is open](../atoms/workflow/ask-when-a-request-leaves-a-product-choice-open.md) |
| Small changes need little process | [design docs only for open questions](../atoms/workflow/design-docs-only-for-open-questions.md) |

## Where it differs

- **Roles against rules.** It says who is speaking; we say what to do. Nothing that we read there shows that
  a named role changes the result.
- **It leads the user through a conversation.** Ours assume that the user knows what they want to ask for.

## What we might learn

1. **Its guide to writing instructions is better than the method is famous for.** Ten tests are put to each
   sentence. The first is the most useful: if this were not here, would you add it today? Others ask whether
   there is a concrete action, a reason and a clear order.
2. **Delete rather than soften.** An instruction that needs hedging is usually one to remove. We tend to add
   an exception.
3. **No instructions for exotic cases.** Their length is paid for on every run, and they help on almost
   none.
4. **Offer to measure after changing a skill.** The rules tell an agent to propose an evaluation, not to
   assume that the new text is better.

## What not to take

- The personas, and the ceremony of facilitated sessions.
- Automated tests on the wording of prompts. They reject these too, and
  [swarm-forge](4134--unclebob--swarm-forge--2026-12-23.md) agrees.

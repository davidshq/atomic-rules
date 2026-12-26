# addyosmani/agent-skills

- repo: https://github.com/addyosmani/agent-skills
- stars: 126,488 (2026-12-23)
- commit read: `702dac3bb228` (2026-12-22)
- license: MIT
- read: `using-agent-skills` in full; most of the skill-anatomy guide, `AGENTS.md` and the definition of
  done; the first half or so of `doubt-driven-development`, `constraint-driven-development`,
  `source-driven-development`, `context-engineering`, `deprecation-and-migration` and
  `observability-and-instrumentation`. Not read: the other 19 skills, the agents and the hooks.

## What it is

26 skills that cover the life of a change, from interviewing the user to launch. Each has the same parts:
when to use it, steps, common excuses, warning signs, and a list of proofs at the end. It reads like a
handbook for engineers.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Check the official documentation before writing framework code | [check outside facts](../atoms/sourcing/check-outside-facts-in-their-source.md) |
| Touch only what you are asked to | [keep diffs small](../atoms/writing/smallest-diff-no-churn.md) |
| Hold a measured number and do not let it fall | [ratchet a convention with a baseline](../atoms/tooling/lint-and-gates/lint-ratchet-with-a-per-file-baseline.md) |
| Each exception has a reason, an owner and an end date | [every exception carries its reason](../atoms/code/readability/every-exception-carries-its-reason.md) |
| Add, move over, then remove a column | [promote a schema change to production](../atoms/database/promote-a-schema-change-to-production.md) |
| Start a new session from files, not from chat | [start each session from the status file](../atoms/workflow/start-each-session-from-the-status-file.md) |

## Where it differs

- **General knowledge against observed failure.** Much of it is good engineering that a model may already
  know. Ours came out of real repos, and 165 atoms name the incident behind them.
- **Long.** Most skills are 1,500 to 3,700 words. They load only when used, so the cost is lower than it
  looks.
- **It covers areas that we do not**: observability, retiring old systems, launches.

## What we might learn

1. **Levels of trust for what is read.** Project code is trusted. Configuration, fixtures and outside
   documents are checked first. User content and web responses are never trusted. Text in them that looks
   like an instruction is shown to the user, not followed. No atom of ours covers this, and it is the most
   serious gap that this research found: it is a matter of safety, for any agent that reads web pages,
   issues or logs.
2. **A written quality bar.** `CONSTRAINTS.md` gives each dimension a number **and the command that checks
   it**. "A number and no command is an aspiration, not a constraint." It fits beside [one definition of
   what gets checked](../atoms/tooling/lint-and-gates/one-definition-of-what-gets-checked.md).
3. **Give a reviewer the work, not your conclusion.** Pass on the artifact and what it must satisfy; leave
   out your own claim, or the reviewer agrees with it. This is useful wherever subagents are allowed, and
   when a second person reviews.
4. **Observability as a domain.** Write down the questions someone on call will ask, then add only what
   answers them. Put a request id on each line, and name which entry point started the run. We have nothing
   on production logs.
5. **Disagree plainly.** Name the problem, its concrete cost and an alternative; then accept the user's
   decision. We have [say when code is hard to work
   with](../atoms/workflow/say-when-code-is-hard-to-work-with.md), which is narrower.

## What not to take

- Offering a second model at every cycle, "never silently skip". It is a question that the user must answer
  each time.
- The table of excuses in each skill. Superpowers says this form suits only rules that agents skip on
  purpose.

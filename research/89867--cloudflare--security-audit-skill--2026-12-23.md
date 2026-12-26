# cloudflare/security-audit-skill

- repo: https://github.com/cloudflare/security-audit-skill
- stars: 89,867 (2026-12-23)
- commit read: `ff8913ca9000` (2026-12-17)
- license: MIT
- read: about two fifths of the 6,100-word `SKILL.md`, and the first part of the diff-review guide and of
  the benchmark's README. Not read: the other reference files and the scripts.

## What it is

A skill for auditing the security of a codebase from its source, for defenders. It has a full audit, which
can use dozens of agents, and a small review of one diff. A benchmark on real vulnerable commits comes with
it.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| A finding names who or what is harmed, and how, or it is not confirmed | [verify a finding before reporting it](../atoms/review/verify-a-finding-before-reporting-or-fixing-it.md) |
| Known findings are kept in a baseline and not reported again | [keep a list of accepted risks](../atoms/review/keep-a-list-of-accepted-risks.md) |
| Missing output means "did not run", never "no findings" | [a check that could not run is reported apart](../atoms/code/recovery/a-check-that-could-not-run-is-not-a-failure.md) |
| Loading the skill does not authorize an audit or new files | [a review request means report and stop](../atoms/review/a-review-request-means-report-and-stop.md) |

## Where it differs

- **One subject, in depth.** We have security atoms spread over several domains, and no procedure for an
  audit.
- **Measured.** The benchmark compares the skill with a control: a prompt of one paragraph.
- **The reviewer is boxed in.** In a diff review the agent has only read and search tools, with no shell and
  no network, and a script sets the exit code of the pipeline.

## What we might learn

1. **Say what a check cannot see.** A table gives each kind of pass, what it finds, **what it misses** and
   what it cost. A reader then does not take a clean result for a safe one. [Findings
   first](../atoms/review/findings-first-by-severity.md) asks for what was checked, and could ask for this
   too.
2. **Take the rules from the target branch.** A review that reads its instructions from the change under
   review lets the author of that change rewrite them. This matters for any repo that reviews outside pull
   requests, and we have no atom on it.
3. **Partial coverage is a failure, not a pass.** This extends our atom on checks that could not run.
4. **Delete text that has no measured effect.** They removed whole parts of the skill after the benchmark
   showed no difference. We have no way yet to find such text among 515 atoms.

## What not to take

- The size of the full audit, 50 to 150 agents. It conflicts with [no subagents without
  permission](../atoms/workflow/no-subagents-without-permission.md).

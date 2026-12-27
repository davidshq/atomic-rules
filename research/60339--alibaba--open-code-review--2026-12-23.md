# alibaba/open-code-review

- repo: https://github.com/alibaba/open-code-review
- stars: 60,339 (2026-12-23)
- commit read: `a5f10efa1469` (2026-12-23)
- license: Apache-2.0
- read: the start of `README.md`, the start of one skill and the reporting steps of another, and the start
  of the rule document for Java. Not read: the program and the other rule documents.

## What it is

A review tool with skills for agents. A program does what must be exact: which files to review, how to group
them and which rules apply to each type. The model does what needs judgment.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Findings with file, line and severity | [findings first, by severity](../atoms/review/findings-first-by-severity.md) |
| Check a finding before it is reported | [verify a finding first](../atoms/review/verify-a-finding-before-reporting-or-fixing-it.md) |
| Changes to an interface are shown | [public interface changes show up in review](../atoms/tooling/lint-and-gates/public-interface-changes-show-up-in-review.md) |
| Rules by file type | [place each convention by when it must fire](../atoms/meta/place-each-convention-by-when-it-must-fire.md) |

## Where it differs

- **A program holds the frame.** The agent does not choose what to look at. Our review atoms trust it to.
- **Rules per language.** There are documents for more than 40 languages and formats. Ours are ordered by
  domain, and only some languages have one.

## What we might learn

1. **Account for every file.** Each changed file is either reviewed or skipped with a reason, and the report
   gives the coverage. A model that reviews a large diff quietly skims, and nobody can tell. This is the
   best idea in the repo, and it needs no tool.
2. **Report changed behavior even when it is not a defect.** What happened before, what happens now, and who
   notices. The author can then say whether it was meant. It helps with [preserve behavior unless
   authorized](../atoms/workflow/preserve-behavior-unless-authorized.md).
3. **Say when not to report.** Each rule document lists the cases that look like the problem and are fine.
   Our atoms seldom give the exception that a reviewer needs.

## What not to take

- The tool itself as a rule. Whether to use it is a project's choice, and its benchmark figures are its own.

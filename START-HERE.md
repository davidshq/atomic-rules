# Start here

The library is too large to read from end to end. These are the atoms to look at first: problems that
most projects working with a coding agent meet early, or that are costly when they happen. They are
grouped by what goes wrong without them, and chosen by judgment, not by a score.

Take the ones that fit; none of them is mandatory. To adopt them, list their ids in `.agents/atoms.yaml`,
as the [README](README.md#adopting-atoms-into-your-repo) describes. An atom's id is the first folder
under `atoms/` and the file name without `.md`, such as `code/yagni`. A command's is
`commands/<name>`, and a skill's is `skills/<name>`.

## Work is lost, or something happens without your say

- [Never discard working-tree changes you did not make](atoms/safety/never-discard-changes-you-did-not-make.md): uncommitted work that is discarded cannot be recovered.
- [Commit only on an explicit request this turn](atoms/git/commit-only-on-an-explicit-request.md): an agent that is able to commit often takes that as permission.
- [A yes covers one action](atoms/safety/a-yes-covers-one-action.md): one approval otherwise turns into a standing one.
- [A hook's refusal is not an error to work around](atoms/safety/a-hook-refusal-is-not-an-error-to-work-around.md): a guard is worth nothing if the agent looks for another route.
- [Name the production database, even when it is local](atoms/safety/name-the-production-database-even-when-it-is-local.md): a test run against the wrong database can wipe real data.

## Secrets or private details leak

- [Scan for secrets before finishing or committing](atoms/safety/no-secrets-get-committed.md): a pushed secret stays in the history and has to be replaced.
- [Nothing private, personal or secret goes into the repo](atoms/safety/nothing-private-in-the-repo.md): local paths and machine names slip in through logs and fixtures.

## The agent does more than you asked

- [YAGNI: build only what the request needs](atoms/code/design/yagni.md): agents tend to add layers and fallbacks nobody needs.
- [Keep diffs small; do not churn](atoms/writing/smallest-diff-no-churn.md): needless rewording hides the real change from the reviewer.
- [Preserve behavior unless the user authorizes a change](atoms/workflow/preserve-behavior-unless-authorized.md): a cleanup should not change what users see.
- [Ask when a request leaves a product choice open](atoms/workflow/ask-when-a-request-leaves-a-product-choice-open.md): a short question costs less than building the wrong thing.
- [A review request means report and stop](atoms/review/a-review-request-means-report-and-stop.md): you decide which findings are worth acting on.

## The agent guesses instead of checking

- [Read the definition before using it](atoms/code/diagnosis/read-the-definition-before-using-it.md): names and arguments written from memory are often wrong.
- [Reuse the helper that already exists](atoms/code/design/reuse-the-helper-that-exists.md): an agent that does not search writes a second copy.
- [Check outside facts that a recommendation rests on](atoms/sourcing/check-outside-facts-in-their-source.md): a confident claim about a library may be out of date or wrong.
- [Read the diff before describing it](atoms/git/read-the-diff-before-describing-it.md): file names do not say what changed.
- [Take today's date from the system](atoms/writing/use-todays-date-from-the-system.md): agents often assume a year from their training data.

## Work is called done when it is not

- [Never weaken a check to make it pass](atoms/testing/diagnosis/never-weaken-a-check-to-make-it-pass.md): loosening the test is the shortest way to a green run.
- [Regression test: a fix lands with a test that fails without it](atoms/testing/what-to-test/regression-test.md): a test that passes on the broken code proves nothing.
- [Record only the coverage actually run](atoms/testing/manual/record-only-the-coverage-actually-run.md): a partial check reported as a full one hides the gap.
- [Review the session's own changes](commands/review-changes.md): a last read of the diff finds leftovers and lost functionality.

## The same things have to be explained again

- [Rules live in the repo, not in the agent's memory](atoms/meta/rules-live-in-the-repo-not-agent-memory.md): a rule in one agent's memory is lost to everyone else.
- [Keep a list of what was decided not to change](atoms/docs/keep-a-not-doing-list.md): agents propose the same rejected idea again and again.
- [A code change updates the reference documentation in the same change](atoms/docs/code-change-updates-its-docs-in-the-same-change.md): the next session trusts the docs, even when they are wrong.
- [Change the source of a generated file, never the file](atoms/docs/never-hand-edit-generated-files.md): the next run of the generator overwrites the edit.

## Matters of taste

Careful people disagree about these, so decide each one for yourself.

- [The user owns the index](atoms/git/user-owns-the-index.md): for people who use staging to review the agent's work.
- [No agent attribution in commits or pull requests](atoms/git/no-agent-attribution.md): some projects want agent work labeled, and others do not.
- [No subagents unless the user allows it for that task](atoms/workflow/no-subagents-without-permission.md): trades speed for lower cost and work you can follow.
- [One spelling variety in new text](atoms/writing/one-spelling-variety-in-new-text.md): for example, American or British spelling.
- [Use only ASCII characters](atoms/writing/ascii-only.md): easier to type, search and diff, but rules out typographic quotes, dashes and symbols.

## After this

- For your language, tool or kind of project, see [By stack](INDEX.md#by-stack) in the index.
- For one topic, such as testing or docs, find its heading in [INDEX.md](INDEX.md), which lists every atom.

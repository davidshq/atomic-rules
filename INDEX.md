# Index of atoms

Written by `check_library.py`. Do not edit by hand.

86 atoms.


## docs

- [The archive is read only when needed, and never edited](atoms/docs/archive-is-read-only-when-needed.md): Archived documents are not read to get oriented and are never edited; open one only when a live document points there or the user asks. (rule, universal, 1 repo, draft)
- [A code change updates the reference documentation in the same change](atoms/docs/code-change-updates-its-docs-in-the-same-change.md): A change that alters what the reference says edits the hand-written page in the same change; a staleness check cannot find wrong prose. (rule, universal, 1 repo, draft)
- [What is completed moves to the archive when it is completed](atoms/docs/completed-work-moves-to-the-archive.md): A finished document, or the finished part of one, moves to an archive; only what is open or still in use stays in the live documents. (rule, universal, 1 repo, draft)
- [A document describes things as they are now](atoms/docs/describe-the-present-not-the-history.md): When a fact changes, rewrite the sentence that states it; do not leave the old text and append "since then" or "as of" notes. (rule, universal, 1 repo, draft)
- [Generated numbers are never written by hand](atoms/docs/generated-numbers-never-by-hand.md): Counts and other figures that a tool computes are written by that tool, at the moment it runs, never edited by hand or narrated in prose. (rule, universal, 1 repo, draft)
- [Keep a dated decision log, and read it before changing direction](atoms/docs/keep-a-dated-decision-log.md): Record each of the user's decisions as one dated row in a log, and read the log before changing direction, design or scope. (rule, universal, 1 repo, draft)
- [Keep a map of where things are](atoms/docs/keep-a-layout-map.md): Maintain one document with a row per file or folder; read it when looking for something and update its row when something is added, moved or repurposed. (rule, universal, 1 repo, draft)
- [The live text says the answer before the question is archived](atoms/docs/live-text-says-the-answer-before-archiving.md): Before an answered question or a finished step moves to the archive, write what it decided into the part of the live document it shapes. (rule, universal, 1 repo, draft)
- [One home per kind of information](atoms/docs/one-home-per-kind-of-information.md): Decide where each kind of fact is written (decisions, measured results, where code lives, status) and write it only there. (pattern, universal, 1 repo, draft)
- [Records live in the repo they describe](atoms/docs/records-live-in-the-repo-they-describe.md): When work spans several repos, a piece of work's plan, decisions, status and to-dos go in the repo it changes; only findings about another repo go there. (rule, universal, 1 repo, draft)
- [To-do files hold what is still to do](atoms/docs/todo-files-hold-only-open-work.md): A done to-do item is removed, not ticked or archived; what is worth keeping about it goes into the permanent document it belongs to. (rule, universal, 1 repo, draft)

## git

- [Ask the user before a command that touches the index](atoms/git/ask-before-index-commands.md): A pre-tool hook on shell tools that raises the permission prompt for commands that stage, stash or reset. (guard, stack, claude-code, 1 repo, draft)
- [Check what is staged each time](atoms/git/check-the-index-each-turn.md): Before any review, commit message or statement about staged changes, run the status commands in that same turn and read the result. (rule, universal, 1 repo, draft)
- [Work on a fork goes on a branch, and is pushed only when asked](atoms/git/fork-work-on-a-branch-push-only-when-asked.md): Changes to a fork of someone else's project go on a branch, never its main branch, in that project's style; push and open pull requests only when the user asks. (rule, universal, 1 repo, draft)
- [Hand work over in the repo's own checkout, one piece at a time](atoms/git/hand-over-in-the-main-checkout.md): Work done in a worktree is brought into the main folder, unstaged and on the branch in progress, one piece after the last is committed. (rule, personal, 1 repo, draft)
- [Merge and tag only on the user's word](atoms/git/merge-and-tag-only-on-the-users-word.md): Never merge a pull request or push a tag without the user saying yes for that action; tag only after the full checks have passed. (rule, universal, 1 repo, draft)
- [A new branch tracks itself, never the main branch](atoms/git/new-branch-tracks-itself.md): Create a branch so that its upstream is a branch of the same name, not the main branch. (rule, universal, 1 repo, draft)
- [No agent attribution in commits or pull requests](atoms/git/no-agent-attribution.md): Never add a co-author trailer or any other line that credits the agent to a commit message or a pull request. (rule, personal, 1 repo, draft)
- [Read the diff before describing it](atoms/git/read-the-diff-before-describing-it.md): Write a commit message or a review from the diff's content, never from file names, a diffstat or recent commit titles. (rule, universal, 1 repo, draft)
- [Refuse a plain move or delete of a tracked file](atoms/git/refuse-plain-move-or-delete-of-tracked-files.md): A pre-tool hook that refuses `mv`, `rm` and their PowerShell forms when the first path is tracked by git. (guard, stack, claude-code, 1 repo, draft)
- [Move tracked files with git mv](atoms/git/rename-tracked-files-with-git-mv.md): Move or rename a tracked file with `git mv`, never a plain `mv`, so that its history follows it. (rule, universal, 1 repo, draft)
- [The user owns the index](atoms/git/user-owns-the-index.md): The agent never stages, unstages or stashes; it leaves changes in the working tree and says which files to stage. (rule, personal, 1 repo, draft)

## meta

- [A guard has tests and a list of what it misses](atoms/meta/a-guard-has-tests-and-listed-limits.md): Keep unit tests beside a hook and a README that states what it asks, what it refuses, its known gaps and how the user can turn it off. (pattern, universal, 1 repo, draft)
- [A rule carries the incident that prompted it](atoms/meta/a-rule-carries-its-incident.md): Follow each rule with a short "Why" that names the specific failure it answers, with the date and what went wrong. (pattern, universal, 1 repo, draft)
- [Enforce by hook a rule that text did not hold](atoms/meta/enforce-a-rule-that-text-did-not-hold.md): When a written rule is broken more than once, move it into a mechanical check, and note in the rule that it is enforced and by what. (pattern, universal, 1 repo, draft)
- [Every rule records who made it and when](atoms/meta/every-rule-records-who-and-when.md): Mark each rule with its author and date, and say so plainly when the agent wrote the rule itself. (pattern, universal, 1 repo, draft)
- [A guard's message says what to do instead](atoms/meta/guard-messages-say-what-to-do-instead.md): A hook's refusal names the hook, the rule it enforces and the action to take instead; it asks the user only for what is the user's to allow. (pattern, universal, 1 repo, draft)
- [A procedure for one occasion lives in a skill](atoms/meta/occasion-procedures-live-in-a-skill.md): Put a recurring occasion's ordered steps in a skill, with one line in the root rules saying when to use it. (pattern, stack, claude-code, 1 repo, draft)
- [One rules file, imported by each tool's own file](atoms/meta/one-rules-file-imported-per-tool.md): Keep the project's rules in one tool-neutral file and make each tool's instructions file a short import of it. (pattern, universal, 1 repo, draft)
- [The planning tool's config carries the rules for its artifacts](atoms/meta/planning-tool-config-carries-artifact-rules.md): Put rules for proposals, designs and task lists in the planning tool's own config, so they apply when those artifacts are generated. (pattern, stack, openspec, 1 repo, draft)
- [A plan names the standing rules once, and states only what differs](atoms/meta/plans-name-standing-rules-once.md): A plan or task list does not restate the project's standing rules; it says "Standing rules: <file>" in one line and names only what this change does differently. (rule, universal, 1 repo, draft)
- [Rules live in the repo, not in the agent's memory](atoms/meta/rules-live-in-the-repo-not-agent-memory.md): Any rule, decision or fact worth keeping is written into the repo; the agent's private memory may hold a copy, never the only copy. (rule, universal, 1 repo, draft)
- [State how rules limit each other](atoms/meta/state-how-rules-limit-each-other.md): Where two rules pull against each other, say in the rule's text which one yields and how far. (pattern, universal, 1 repo, draft)
- [Topic files imported by the root rules file](atoms/meta/topic-files-imported-by-the-root.md): Move a long topic out of the root rules file into its own file, leaving a one-line pointer and an import; tell tools that cannot import to read each file. (pattern, universal, 1 repo, draft)

## python

- [Every Python definition gets a docstring](atoms/python/docstrings-on-everything.md): Each module, class, function and method the agent writes or edits gets a docstring, including tests, nested helpers and private names. (rule, stack, python, 1 repo, draft)
- [The linter enforces docstrings](atoms/python/lint-enforces-docstrings.md): Turn on the linter's missing-docstring checks in the project's config, and turn off the duplicate checks of any second linter. (guard, stack, python, 1 repo, draft)

## review

- ["Review changes" means the repo the session is working in](atoms/review/review-the-repo-in-session-not-the-open-file.md): A review request refers to the repo the conversation has been working in, not the one whose file the editor happens to show; when in doubt, ask. (rule, universal, 1 repo, draft)
- [A named panel of reviewers, role-played inline](atoms/review/role-played-review-panel.md): Define "the panel" as a fixed set of reviewer roles the agent plays itself, and give its view and recommendation with every decision put to the user. (rule, personal, 1 repo, draft)

## safety

- [A hook's refusal is not an error to work around](atoms/safety/a-hook-refusal-is-not-an-error-to-work-around.md): When a hook or a permission refuses an action, do what its message says; do not look for another route to the same end. (rule, universal, 1 repo, draft)
- [A yes covers one action](atoms/safety/a-yes-covers-one-action.md): Permission given for one command or one task does not carry over to the next one of the same kind. (rule, universal, 1 repo, draft)
- [A helper script is tried alone first and never retries without a limit](atoms/safety/helper-scripts-bounded-retries.md): A script the agent writes to run beside a check is first run by itself, and it caps its retries, above all its logins. (rule, universal, 1 repo, draft)
- [Mask local paths at the moment output is recorded](atoms/safety/mask-local-paths-when-recording-output.md): The tools that record expected output replace the machine's local folder with a placeholder before writing, so no path reaches a fixture. (guard, universal, 1 repo, draft)
- [No run on the user's machine that can interrupt the user](atoms/safety/no-runs-that-interrupt-the-user.md): Do not start a run on the user's machine that can raise a system dialog, open a window or take focus; try one case first. (rule, universal, 1 repo, draft)
- [Nothing private, personal or secret goes into the repo](atoms/safety/nothing-private-in-the-repo.md): No full local paths, machine names, network shares, tokens or passwords in committed files, recorded outputs or commit messages; use placeholders. (rule, universal, 1 repo, draft)
- [A reference clone is read-only](atoms/safety/reference-clones-are-read-only.md): A clone kept beside the project as a reference or a fixed comparison target is never modified; notes about it go in this project. (rule, universal, 1 repo, draft)
- [Refuse writes into a read-only folder](atoms/safety/refuse-writes-to-read-only-paths.md): A pre-tool hook on Write and Edit that refuses any file whose resolved path lies under a folder declared read-only. (guard, stack, claude-code, 1 repo, draft)
- [Scan files from CI before they enter the repo](atoms/safety/scan-ci-output-before-it-enters-the-repo.md): Before applying files a CI run produced, refuse any that hold the runner's paths, host name or account; apply without staging. (guard, universal, 1 repo, draft)
- [Scan release artifacts before publishing them](atoms/safety/scan-release-artifacts-before-publishing.md): Build the release files as a candidate that publishes nothing, then scan each for private paths and license problems before the tag is pushed. (rule, universal, 1 repo, draft)
- [Scan tracked files for private paths](atoms/safety/scan-tracked-files-for-private-paths.md): A script that flags local paths, home folders, temp folders and network shares in tracked files; run it on every change. (guard, universal, 1 repo, draft)

## sourcing

- [What the agent wrote is not the user's ruling](atoms/sourcing/agent-text-is-not-a-user-ruling.md): Before citing a record as a reason, check who decided it and that it is current; the agent's own earlier recommendation is never "what was decided". (rule, universal, 1 repo, draft)
- [Check outside facts that a recommendation rests on](atoms/sourcing/check-outside-facts-in-their-source.md): A claim about another language, library, tool or standard that is given as a reason is checked in its documentation or source, with the source named. (rule, universal, 1 repo, draft)
- [Say for each outside project what may be taken from it](atoms/sourcing/classify-outside-code-by-what-may-be-taken.md): List each outside codebase the project touches with a tier (reference only, small pieces, or a fork contributed back) and the license reason for it. (rule, universal, 1 repo, draft)
- [Check dependency licenses in CI](atoms/sourcing/dependency-license-policy-in-ci.md): A dependency checker in CI refuses a dependency whose license the project's policy excludes. (guard, universal, 1 repo, draft)
- [When a rule stands in the way, follow it and ask](atoms/sourcing/follow-the-rule-and-ask-when-it-is-in-the-way.md): When a rule conflicts with what the user now asks or with the better design, keep to it, raise it, and do the work both answers share. (rule, universal, 1 repo, draft)

## testing

- [A clean-machine check when packaging changed](atoms/testing/clean-machine-check-when-packaging-changed.md): Before a release, install and run the candidate on a clean machine, but only when packaging, install or download code changed. (rule, universal, 1 repo, draft)
- [A known environment fault is reported as "not tested"](atoms/testing/environment-failure-is-not-a-product-failure.md): When a check fails for a known fault of the environment, report it as not tested, never as a fault of the program, and do not troubleshoot the environment. (rule, universal, 1 repo, draft)
- [Heavy runs go off the workstation](atoms/testing/heavy-runs-off-the-workstation.md): Run a whole suite on a separate machine or runner, not on the machine the user is working at; ask first if it cannot be done there. (rule, universal, 1 repo, draft)
- [Large runs go once, at the end of a change](atoms/testing/large-runs-once-at-the-end-of-a-change.md): Within one change, check each step with fast targeted tests and run the large suite once, in the last step, unless one of three conditions holds. (rule, universal, 1 repo, draft)
- [A run's machine time is the user's time](atoms/testing/machine-time-is-the-users-time.md): Never call a run cheap because only a machine runs it; size each run to what the change can touch, and announce the duration of long ones. (rule, universal, 1 repo, draft)
- [Mark tests that disturb the user, and skip them on the workstation](atoms/testing/mark-and-skip-tests-that-disturb-the-user.md): A test that opens a port, uses the clipboard or similar carries a marker; the runner skips it on the user's machine unless an opt-in variable is set. (guard, universal, 1 repo, draft)
- [No heavy work beside a run that has timeouts](atoms/testing/no-heavy-work-beside-a-timed-run.md): While the full suite runs, keep other runs on the same machine small, and hand files over without the quick suite, saying that it has not run. (rule, universal, 1 repo, draft)
- [No large run that the next one would cover anyway](atoms/testing/no-redundant-large-runs.md): Before proposing a large run, look at what ran last; an unmerged branch gets no full run, and the agent's own task list is not a reason. (rule, universal, 1 repo, draft)
- [A failure that passes when run again alone is reported in one line](atoms/testing/pass-on-rerun-is-reported-in-one-line.md): A test that failed in the suite, passes alone and did not crash is reported in one line; do not list it as flaky or propose troubleshooting it. (rule, universal, 1 repo, draft)
- [Read a run's output from its log](atoms/testing/read-the-log-never-rerun-to-read.md): Send a run's output to a log and read the result there; never start the run again in order to see it. (rule, universal, 1 repo, draft)
- [Three tiers of checks, each at its own moment](atoms/testing/three-tiers-of-checks.md): Run targeted tests while working, the quick suite before handing files over, and the full suite at a merge; say what ran, what stood and why. (rule, universal, 1 repo, draft)

## tooling

- [A program left running comes from a build folder of its own](atoms/tooling/long-running-builds-get-their-own-build-folder.md): A session that leaves a build of the project running in the background builds it into a separate folder, never the shared debug or release folder. (rule, stack, windows, 1 repo, draft)
- [Text with backslashes does not go through the shell](atoms/tooling/no-backslash-text-through-the-shell.md): Write text that contains a backslash with the file tools or a script file, never in a heredoc, an inline script, sed or printf in the shell tool. (rule, stack, claude-code+bash, 1 repo, draft)
- [Refuse shell commands that pass backslash text to a writer](atoms/tooling/refuse-backslash-text-in-shell-commands.md): A pre-tool hook on Bash that refuses a backslash in a heredoc body or in a command that runs an inline script or writes with sed or awk. (guard, stack, claude-code+bash, 1 repo, draft)
- [Scan tracked files for stray control bytes](atoms/tooling/scan-for-stray-control-bytes.md): A script that flags bytes 0x00 to 0x1F other than tab, LF and the CR of CRLF in tracked text files, skipping byte-exact fixtures. (guard, universal, 1 repo, draft)
- [Scratch files go only under the scratch folder](atoms/tooling/scratch-files-only-under-the-scratch-folder.md): A pre-tool hook that refuses a file written into the build folder unless it is under the scratch folder or the checks' own folder. (guard, stack, claude-code, 1 repo, draft)

## workflow

- [A concern the user ruled out stays out](atoms/workflow/a-ruled-out-concern-stays-out.md): Once the user has said a consideration does not apply to some kind of work, never count it as a cost or a reason there again. (rule, universal, 1 repo, draft)
- [Count effort in the agent's time, not a person's](atoms/workflow/count-effort-in-agent-time.md): When weighing whether something is worth doing, estimate how long the agent takes, and name the cost that actually remains. (rule, universal, 1 repo, draft)
- [A design document only for a change that needs a design](atoms/workflow/design-docs-only-for-open-questions.md): Write a proposal and design for a change with an open question, wide reach or a new mechanism; build a small settled change directly, with its usual records. (rule, universal, 1 repo, draft)
- [The review comes before the final long run](atoms/workflow/external-review-before-the-final-long-run.md): Wait for the pull request's review and commit its fixes before starting the long pre-merge run, so that the run tests the final code once. (rule, universal, 1 repo, draft)
- [A run does not stop the work beside it](atoms/workflow/keep-working-while-a-run-goes.md): While a run goes on, keep working on what does not depend on it; wait only for what reads its result and for the files it still reads or writes. (rule, universal, 1 repo, draft)
- [No subagents unless the user allows it for that task](atoms/workflow/no-subagents-without-permission.md): Do the work inline and in order; spawn a helper agent only when the user has allowed it for that task, and tell it not to spawn helpers of its own. (rule, personal, 1 repo, draft)
- [Paperwork goes at the merge, not at each change](atoms/workflow/paperwork-at-merge-cadence.md): Reviews, status rewrites and questions about kept behaviors are done once per merge; open questions wait on a silent list. (rule, universal, 1 repo, draft)
- [Review the upstream project's new commits at each release](atoms/workflow/review-upstream-commits-at-each-release.md): At each merge into the main branch, read every upstream commit since the last review and give each one a recorded result. (rule, universal, 1 repo, draft)
- [Settle the version before the merge starts](atoms/workflow/settle-the-version-before-the-merge.md): At the start of a merge into the main branch, ask which version it brings, then set that version everywhere at once. (rule, universal, 1 repo, draft)
- [Start each session from the status file](atoms/workflow/start-each-session-from-the-status-file.md): Keep one status file with the current phase and next steps, and read it at the start of every session. (rule, universal, 1 repo, draft)
- [A timed default instead of a question that blocks](atoms/workflow/timed-default-instead-of-a-blocking-question.md): For a routine choice with a safe default, ask in a plain message, name the default and a 60-second wait, then proceed. (rule, universal, 1 repo, draft)

## writing

- [A commit message says what changed and why](atoms/writing/commit-messages-say-what-and-why.md): A subject of about 50 characters that completes "If applied, this commit will…", and a body wrapped at 72 that names the specific behaviors, files or fixes. (rule, universal, 1 repo, draft)
- [No profanity](atoms/writing/no-profanity.md): The agent uses no profanity anywhere, and removes it from the repo's own text when found, while copied text keeps its words. (rule, personal, 1 repo, draft)
- [One spelling variety in new text](atoms/writing/one-spelling-variety-in-new-text.md): New prose, comments, identifiers and file names use one spelling variety; existing text is not swept, and copied text keeps its own. (rule, personal, 1 repo, draft)
- [Keep diffs small; do not churn](atoms/writing/smallest-diff-no-churn.md): Fix what is wrong or missing and leave correct text and surrounding code as they are, even where they could be better worded. (rule, universal, 1 repo, draft)
- [Write plainly and specifically](atoms/writing/write-plainly-and-specifically.md): Short sentences with one idea each, the point first and references after it, and the specifics kept: names, counts, exact messages. (rule, universal, 1 repo, draft)

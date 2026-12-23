# Index of atoms

Written by `check_library.py`. Do not edit by hand.

515 atoms.


## bash

- [A script is functions and one call to main](atoms/bash/a-script-is-functions-and-one-call-to-main.md): Put a script's work in functions and end it with `main "$@"`; move shared code to a library file rather than making a script that can also be sourced. (rule, stack, bash, 1 repo, draft)
- [Declare an associative array before anything uses it](atoms/bash/declare-associative-arrays-before-use.md): Run `declare -A` (with `-g` inside a function) before the first use of an associative array; without it, all text keys fall into element 0. (rule, stack, bash, 1 repo, draft)
- [Declare a local variable apart from the command that fills it](atoms/bash/declare-local-apart-from-the-command.md): Write `local x` and `x=$(command)` as two lines; `local x=$(command)` always succeeds and hides the command's failure. (rule, stack, bash, 1 repo, draft)
- [An exit trap finishes its clean-up and keeps the exit code](atoms/bash/exit-traps-finish-and-keep-the-exit-code.md): Save `$?` first in an EXIT trap, turn `set -e` off, tolerate unset variables, and leave with the saved status. (rule, stack, bash, 1 repo, draft)
- [Find a file's own folder from BASH_SOURCE](atoms/bash/find-the-script-folder-from-bash-source.md): Take a script's or library's own folder from `${BASH_SOURCE[0]}`, not from `$0` or the current folder, and check the path again after moving the file. (rule, stack, bash, 1 repo, draft)
- [Give commands that can hang a timeout](atoms/bash/give-commands-that-can-hang-a-timeout.md): In a script nobody watches, run each command that may block on a lock, a device or a network under `timeout`, and treat exit codes 124 and 137 as a case apart. (rule, stack, bash, 1 repo, draft)
- [Know where set -e does not stop](atoms/bash/know-where-set-e-does-not-stop.md): `set -e` is off inside anything used as a condition and inside `$(...)`; check failures there yourself, and catch an expected failure with `|| rc=$?`. (rule, stack, bash, 1 repo, draft)
- [ShellCheck and shfmt settle Bash style](atoms/bash/lint-with-shellcheck-and-format-with-shfmt.md): Run ShellCheck and shfmt on every Bash file, in the commit hook or CI; write no style rules or checks of your own for what they cover. (rule, stack, bash, 1 repo, draft)
- [Match literal text as literal text](atoms/bash/match-literal-text-as-literal-text.md): Use `grep -F --` for a value that is not a pattern, and compare whole fields when only an exact match counts: a plain grep reads dots as wildcards. (rule, stack, bash, 1 repo, draft)
- [Prompts and messages go to standard error](atoms/bash/messages-for-people-go-to-stderr.md): Standard output carries only a function's or script's result; prompts, progress and errors go to standard error with `>&2`. (rule, stack, bash, 1 repo, draft)
- [Never use printed file names as a list](atoms/bash/never-parse-ls-or-find-output.md): Loop over files with a glob, or with `find -print0` and `read -d ''`; never over the output of `ls` or `find`. (rule, stack, bash, 1 repo, draft)
- [No bare tests or increments under set -e](atoms/bash/no-bare-tests-or-increments-under-set-e.md): Under `set -e`, use `if` rather than `[[ ... ]] && command` as a function's last line, and `n=$((n + 1))` rather than `((n++))`. (rule, stack, bash, 1 repo, draft)
- [Prefix the names in a function that returns by variable name](atoms/bash/prefix-the-names-in-functions-that-return-by-name.md): In a function that writes to a variable named by its caller, with `local -n` or `printf -v`, give every local name a prefix no caller would use. (rule, stack, bash, 1 repo, draft)
- [Quote every expansion and build lists in arrays](atoms/bash/quote-expansions-and-build-lists-in-arrays.md): Quote every variable and command substitution; keep lists and command lines in arrays, expanded as `"${args[@]}"`, never in a string. (rule, stack, bash, 1 repo, draft)
- [Quote the heredoc delimiter unless you want expansion](atoms/bash/quote-the-heredoc-delimiter.md): Write `<<'EOF'` when the text must stay as it is, such as a generated script; use a plain `<<EOF` only to fill in values. (rule, stack, bash, 1 repo, draft)
- [Read every line, in a loop that runs in this shell](atoms/bash/read-every-line-and-keep-the-loop-in-this-shell.md): Read lines with `while IFS= read -r line || [[ -n "$line" ]]`, and feed the loop with a redirect or `< <(command)`, not a pipe. (rule, stack, bash, 1 repo, draft)
- [Run a critical command first, then filter its output](atoms/bash/run-a-critical-command-before-filtering-its-output.md): When a command's failure matters, store its output and status first and filter the stored text; do not pipe it straight into `grep` or `head`. (rule, stack, bash, 1 repo, draft)
- [Scheduled scripts do not rely on the login PATH](atoms/bash/scheduled-scripts-do-not-rely-on-path.md): A script run by cron or systemd sets the PATH it needs and checks that each command exists before it starts work. (rule, stack, bash+cron+systemd, 1 repo, draft)
- [Strict mode in scripts, explicit checks in libraries](atoms/bash/strict-mode-in-scripts-explicit-checks-in-libraries.md): Start every main script with `set -euo pipefail`; a sourced library does not set it, and handles each failure itself with a return code. (rule, stack, bash, 1 repo, draft)
- [Temporary files come from mktemp](atoms/bash/temporary-files-come-from-mktemp.md): Create temporary files and folders only with `mktemp`, never under a name you made up, and remove them in an exit trap. (rule, stack, bash, 1 repo, draft)
- [Check that a value is a number before doing arithmetic with it](atoms/bash/validate-a-number-before-arithmetic.md): Match a value from outside against `^[0-9]+$` before it reaches `$(( ))`, `(( ))` or `[[ -gt ]]`, which can run code hidden in it. (rule, stack, bash, 1 repo, draft)

## code

- [A cache does not decide who is locked out](atoms/code/a-cache-does-not-decide-who-is-locked-out.md): A store that spreads changes with a delay may be used to grant access, not to withdraw it; when withdrawing, remove the thing itself too. (rule, universal, 1 repo, draft)
- [A check that could not run is not a failure](atoms/code/a-check-that-could-not-run-is-not-a-failure.md): Keep "down" apart from "could not tell"; when the check's own tool or network is missing, log it and take no action that interrupts anything. (rule, universal, 1 repo, draft)
- [A comment that claims an invariant names its test](atoms/code/a-comment-that-claims-an-invariant-names-its-test.md): When a comment says that something always or never happens, it names the test that would fail if it were false; without one, write the test or cut the claim. (rule, universal, 1 repo, draft)
- [A counter that restarts gets a new baseline](atoms/code/a-counter-that-restarts-gets-a-new-baseline.md): When a counter you compare between runs starts again, because its owner was replaced or restarted, store a new baseline instead of reporting a drop. (rule, universal, 1 repo, draft)
- [A missing record is not proof of a delete](atoms/code/a-missing-record-is-not-a-delete.md): Delete the other copy only on positive evidence that the user deleted it; a failed lookup, a 404 or an entry missing from one snapshot means unknown. (rule, universal, 2 repos, draft)
- [A number shows where it comes from](atoms/code/a-number-shows-where-it-comes-from.md): Do not leave a number or a string whose origin a reader cannot see; give it a named constant that says what it is. (rule, universal, 2 repos, draft)
- [Ask what can run during each await](atoms/code/ask-what-can-run-during-each-await.md): For every `await` in code that reads, waits and then writes, ask what can run in the gap; keep work on one item in order and recheck before writing. (rule, universal, 1 repo, draft)
- [Ask whether it changed before downloading](atoms/code/ask-whether-it-changed-before-downloading.md): Store the ETag of a resource you fetch repeatedly and send it with `If-None-Match`; on a 304 answer, keep your copy and renew its time. (rule, universal, 1 repo, draft)
- [Automatic recovery goes from narrow to wide](atoms/code/automatic-recovery-goes-from-narrow-to-wide.md): A program that repairs things by itself first logs, then fixes only the broken part, and touches everything only as a last step that can be turned off. (rule, universal, 1 repo, draft)
- [A batch job states what one failed item does](atoms/code/batch-jobs-state-their-failure-strategy.md): Decide and document whether a batch stops at the first failure or carries on; one that carries on lists the failed items at the end. (rule, universal, 2 repos, draft)
- [Bound recursion over user input](atoms/code/bound-recursion-over-user-input.md): Code that follows includes, imports or nesting in a user's input detects cycles by canonical path, limits the depth, and shows the chain in the error. (rule, universal, 1 repo, draft)
- [Build the smallest thing that meets the request](atoms/code/build-the-smallest-thing-that-meets-the-request.md): No new layer, injection point, cache or fallback the request does not need; prefer a fix that removes code or restores what was there to a new mechanism. (rule, universal, 4 repos, draft)
- [Cache a failed lookup briefly](atoms/code/cache-a-failed-lookup-briefly.md): Remember for a few minutes that a lookup failed, so that every redraw or loop does not repeat a request that has just failed. (rule, universal, 1 repo, draft)
- [Centralize shared copy, not every label](atoms/code/centralize-shared-copy-not-every-label.md): Put user-facing text in a shared module only when it must match across surfaces, cross client and server, or teach product vocabulary; keep one-offs inline. (rule, universal, 1 repo, draft)
- [Check fuzzy search results for an exact match](atoms/code/check-fuzzy-search-results-for-an-exact-match.md): A search endpoint returns similar things; before acting on a hit as "the" record, compare the exact field yourself, and do nothing if several match. (rule, universal, 1 repo, draft)
- [Check the real state before a critical action](atoms/code/check-the-real-state-before-a-critical-action.md): Before an action with consequences, read the actual state, not a cached one; and when an operation fails, check whether its goal is already met. (rule, universal, 1 repo, draft)
- [Child-process handlers act once and clean up](atoms/code/child-process-handlers-settle-once.md): A Node child process can emit both `error` and `exit`; guard side effects that must happen once, and remove its output listeners on `error` and `close`. (rule, stack, nodejs, 1 repo, draft)
- [Clean up before process.exit](atoms/code/clean-up-before-process-exit.md): In Node, `process.exit()` skips pending `finally` blocks and unwritten output; close and flush first, or set `process.exitCode` and let the program end. (rule, stack, nodejs, 1 repo, draft)
- [Deduplicate on everything that identifies the item](atoms/code/deduplicate-on-every-identifying-attribute.md): Build the key for removing duplicates from every attribute that tells two items apart, and test it with two items that differ in only one. (rule, universal, 1 repo, draft)
- [Delete what loses its last caller, in the same change](atoms/code/delete-what-loses-its-last-caller.md): When a change removes the last use of a module, service or event, delete it in that change, with its tests and any emitters or listeners left unpaired. (rule, universal, 2 repos, draft)
- [Derive what is installed from the files, not from a ledger](atoms/code/derive-the-state-do-not-keep-a-second-ledger.md): Work out what is deployed or installed from the files at the destination; keep no separate record that the destination cannot confirm. (rule, universal, 1 repo, draft)
- [Prefer a new value to changing an existing one](atoms/code/do-not-change-what-the-caller-passed-in.md): Prefer making a new value to mutating one, above all one that other code can see; where changing in place is the better choice, keep it local or say so. (rule, universal, 1 repo, draft)
- [A doc comment says what the name does not](atoms/code/doc-comments-say-what-the-name-does-not.md): A documentation comment adds units, edge cases, failure conditions or the reason; leave out one that repeats the name, and sections that would be empty. (rule, universal, 2 repos, draft)
- [Errors keep their cause and are never swallowed](atoms/code/errors-keep-their-cause-and-are-never-swallowed.md): Never catch an error and drop it; handle and log it, or wrap it with context and rethrow, with the original as the cause. (rule, universal, 3 repos, draft)
- [Every exception to a convention carries its reason](atoms/code/every-exception-carries-its-reason.md): Disabling a lint rule, opting out of a convention or raising an allowance needs a written reason beside it; a rule you disagree with is changed, not dodged. (rule, universal, 2 repos, draft)
- [Every network call has a timeout](atoms/code/every-network-call-has-a-timeout.md): Give each network call a time limit, and handle a timeout as its own case, apart from "the other side said no". (rule, universal, 1 repo, draft)
- [Keep an existing project's stack; preferences are for new ones](atoms/code/existing-stack-before-preferred-stack.md): In an existing project use the libraries it already uses; the preferred stack applies only to a new project, and there you may suggest something better. (rule, personal, 1 repo, draft)
- [Exit codes say what failed](atoms/code/exit-codes-say-what-failed.md): Give each kind of failure a command line tool can have its own exit code, name the codes in one place, and list them in the help text. (rule, universal, 1 repo, draft)
- [Extract shared logic on the second copy](atoms/code/extract-on-the-second-copy.md): When two places repeat the same logic, extract it now; stop where sharing would need mode flags or optional props, and share only the identical core. (rule, universal, 3 repos, draft)
- [Extract when a file's responsibilities pile up](atoms/code/extract-when-responsibilities-pile-up.md): Split a module when it has two reasons to change, leaks internals or you are already editing it; a small diff is no reason to grow an orchestrator. (rule, universal, 1 repo, draft)
- [Fix the fault, not the mechanism around it](atoms/code/fix-the-fault-not-the-mechanism.md): When one caller or setting breaks under a shared mechanism, fix that case; do not switch the mechanism off for everyone to make the symptom go away. (rule, universal, 1 repo, draft)
- [Follow an existing pattern, and name it](atoms/code/follow-an-existing-pattern-and-name-it.md): Build new code in the shape of code the project already has, and name the file or class being followed; propose a new pattern only when none fits. (rule, universal, 1 repo, draft)
- [Group modules by feature, not by kind](atoms/code/group-modules-by-feature-not-by-kind.md): Split a large module by the subject it deals with (graphics, files, audio), not by technical kind, so that one feature's code sits in one file. (rule, personal, 1 repo, draft)
- [Handle the exceptions first and return](atoms/code/handle-the-exceptions-first-and-return.md): Check for invalid input and special cases at the top of a function and return or throw there, so the main path is not nested. (rule, universal, 2 repos, draft)
- [Hold back a suspicious update](atoms/code/hold-back-a-suspicious-update.md): When an import would change a stored record in an implausible way, put the new version aside with the reason and keep the old one until it is checked. (rule, universal, 1 repo, draft)
- [Keep a misleading public name, and document it](atoms/code/keep-a-misleading-public-name-and-document-it.md): Do not rename a field or function that others already use because the name is poor; say in its documentation what it really means. (rule, personal, 1 repo, draft)
- [Keep the raw data and rebuild the rest](atoms/code/keep-the-raw-data-and-rebuild-the-rest.md): Store input exactly as it came and never rewrite it; make every index, summary and export derivable from it with one command. (pattern, universal, 1 repo, draft)
- [Limit how often automatic recovery acts](atoms/code/limit-how-often-recovery-acts.md): Cap automatic repairs per time window and set a minimum gap between them, but keep checking and logging while the repairs are held back. (rule, universal, 1 repo, draft)
- [Many failures at once have one cause](atoms/code/many-failures-at-once-have-one-cause.md): When all or most targets fail in the same check, treat it as one shared fault: one report and one repair attempt, not one for each target. (rule, universal, 1 repo, draft)
- [Mark comments meant only for the reviewer, and remove them before merge](atoms/code/mark-review-only-comments.md): A comment that explains the change to the reviewer starts with a fixed marker such as "PR:" and is deleted before the pull request merges. (rule, universal, 1 repo, draft)
- [Name a condition that is not obvious](atoms/code/name-a-condition-that-is-not-obvious.md): Put a compound condition or a regular expression in a variable or function whose name says what it means; never nest one ternary in another. (rule, universal, 1 repo, draft)
- [No drip conversions](atoms/code/no-drip-conversions.md): Do not migrate an old pattern file by file as files are touched; convert it in one named change, or leave it. (rule, universal, 1 repo, draft)
- [No new uses of deprecated APIs](atoms/code/no-new-uses-of-deprecated-apis.md): Never introduce or extend an API marked deprecated; use the documented replacement. (rule, universal, 5 repos, draft)
- [No success message after a failure](atoms/code/no-success-message-after-a-failure.md): Report success only where the operation succeeded, return a failure the caller can see, and log what this path really did, fallbacks included. (rule, universal, 2 repos, draft)
- [No test-only hooks in production code](atoms/code/no-test-hooks-in-production-code.md): Production modules import their dependencies directly; tests replace them with module mocks or stubbed globals kept in the spec, not injection points. (rule, stack, javascript+typescript+python+ruby, 1 repo, draft)
- [No translation catalog before a second language ships](atoms/code/no-translation-catalog-before-a-second-language.md): Keep user-facing strings as plain code until a second language actually ships; do not build a translation catalog in advance. (rule, universal, 1 repo, draft)
- [One constant for values that two layers share](atoms/code/one-constant-for-values-two-layers-share.md): When one layer validates a set of values and another renders or offers them, both read a single constant so the two cannot drift apart. (rule, universal, 1 repo, draft)
- [One program writes each field](atoms/code/one-program-writes-each-field.md): When two programs share a database, each field has one program that writes it, and the program that writes a table also owns its migrations. (rule, universal, 1 repo, draft)
- [One rate budget for all callers](atoms/code/one-rate-budget-for-all-callers.md): Count every call to a rate-limited service against one shared budget, stop before the limit is reached, and remember the wait across restarts. (rule, universal, 2 repos, draft)
- [One word per concept, across code, UI and docs](atoms/code/one-word-per-concept.md): Before naming something new, check what the rest of the app calls the same idea, and use that word in code, interface and documentation alike. (rule, universal, 1 repo, draft)
- [Use only what the target machine has](atoms/code/only-tools-the-target-machine-has.md): Code for a constrained machine uses only the tools installed there; do not add or suggest a runtime or utility, and check each command before planning on it. (rule, universal, 1 repo, draft)
- [Another program's ids are a cache, not an identity](atoms/code/outside-ids-are-a-cache-not-an-identity.md): Store an outside id together with a property that does not change, compare that property before acting on the id, and find the item again if it differs. (rule, universal, 1 repo, draft)
- [Parse quoted text with a parser, not a pattern](atoms/code/parse-quoted-text-with-a-parser.md): Read text that has quotes, escapes or comments with a real parser or one pass over the characters that tracks the quotes, never with patterns or cuts. (rule, universal, 1 repo, draft)
- [Parse true and false explicitly](atoms/code/parse-true-and-false-explicitly.md): Text from a form, an environment variable or a scraper is not a boolean: the string "false" counts as true; accept a fixed list of words. (rule, universal, 1 repo, draft)
- [Pass arguments as a list, not as a shell string](atoms/code/pass-arguments-as-a-list-not-a-shell-string.md): Start another program with a list of arguments and no shell; never build a command line by joining text that came from outside. (rule, universal, 1 repo, draft)
- [Read a growing file only up to its last full line](atoms/code/read-a-growing-file-up-to-its-last-full-line.md): When you follow a file that another program appends to, process only up to the last newline, and save the position after the work is stored. (rule, universal, 1 repo, draft)
- [Read settings through one module](atoms/code/read-settings-through-one-module.md): Only the config module reads environment variables; it parses, defaults and validates them at startup, and everything else takes its values from there. (rule, universal, 4 repos, draft)
- [Read shared state once per run](atoms/code/read-shared-state-once-per-run.md): Read the state several steps depend on once at the start and pass it to them, so that all steps decide from the same facts. (rule, universal, 2 repos, draft)
- [Read the definition before using it](atoms/code/read-the-definition-before-using-it.md): Before writing code that depends on a type or function, open its definition and check names, arguments and ownership; do not write from memory. (rule, universal, 2 repos, draft)
- [Refactors ship as their own changes](atoms/code/refactors-ship-as-their-own-changes.md): Open a refactor-only change only when asked; a wanted refactor ships on its own, not mixed into feature work. (rule, universal, 1 repo, draft)
- [Refuse to start with a default secret](atoms/code/refuse-to-start-with-a-default-secret.md): In production, or whenever sign-in is on, the program does not start while a secret still has its development default; a warning is not enough. (rule, universal, 1 repo, draft)
- [Release what you register](atoms/code/release-what-you-register.md): Everything a component registers (listener, timer, connection) is released when it is unloaded, through the host's own registration helper if it has one. (rule, universal, 1 repo, draft)
- [Remove debug code, do not comment it out](atoms/code/remove-debug-code-do-not-comment-it-out.md): Before finishing, search the diff for debug output, hard-coded log paths and commented-out code, and delete them; keep lasting debug output behind a switch. (rule, universal, 2 repos, draft)
- [Report a repeated problem once](atoms/code/report-a-repeated-problem-once.md): The first time a problem occurs in a run, log it as a warning; log its repeats at debug level, and do not show the user the same notice again. (rule, universal, 2 repos, draft)
- [Report every error, not just the first](atoms/code/report-every-error-not-just-the-first.md): A compiler, validator or importer collects the errors it finds and carries on, and a test asserts that one bad input yields several of them. (rule, universal, 1 repo, draft)
- [Retries are bounded, back off, and cover only transient errors](atoms/code/retries-are-bounded-and-only-for-transient-errors.md): Retry only failures that can pass on their own, a fixed number of times with growing delays, and log the attempt, the limit and the delay. (rule, universal, 4 repos, draft)
- [Reuse the helper that already exists](atoms/code/reuse-the-helper-that-exists.md): Before writing a parameter cast, permission check, formatting helper or similar, search the project's shared helpers for one and use it. (rule, universal, 2 repos, draft)
- [Use the corrected value, not the one you checked](atoms/code/save-the-value-you-corrected.md): When validation fills in a default, converts or limits a value, the rest of the program must receive the corrected value, and a test must show it does. (rule, universal, 1 repo, draft)
- [Scheduled runs hold a lock](atoms/code/scheduled-runs-hold-a-lock.md): A job started on a schedule takes a lock before it does anything and ends if another run holds it; a crashed run must not leave the lock behind. (rule, universal, 2 repos, draft)
- [Send only the fields you own](atoms/code/send-only-the-fields-you-own.md): When you update a record in another system, send just the changed fields your program is responsible for; never send empty values for the rest. (rule, universal, 1 repo, draft)
- [Serve the last good copy, and say so](atoms/code/serve-the-last-good-copy-and-say-so.md): When a refresh fails and an older copy is stored, show the older copy with a note that it is old; fail only when there is nothing to show. (rule, universal, 1 repo, draft)
- [Put a worked example beside a comparison that can be read backwards](atoms/code/show-an-example-beside-a-directional-comparison.md): Where a comparison's direction is easy to invert, such as versions or ranges, add a one-line comment with concrete values and the expected result. (rule, universal, 1 repo, draft)
- [Shut down cleanly on a signal](atoms/code/shut-down-cleanly-on-a-signal.md): A program that holds connections or writes files handles SIGINT and SIGTERM: it cleans up, then exits; a second signal makes it exit at once. (rule, universal, 1 repo, draft)
- [Stop calling a service that keeps failing](atoms/code/stop-calling-a-service-that-keeps-failing.md): In a long batch, slow down when the failure rate rises, and after several bad batches in a row stop calling the service for a set time. (rule, universal, 1 repo, draft)
- [Style configs first, then written guidelines, then the code](atoms/code/style-from-config-then-guidelines-then-code.md): Take style from the file's linter and formatter config, then the design system and written guidelines, and the code last; raise better code as a question. (rule, universal, 2 repos, draft)
- [Suggest refactorings and let the user pick](atoms/code/suggest-refactorings-and-let-the-user-pick.md): Asked to refactor, first list the few changes with a clear benefit, each with before and after, and change nothing until the user has chosen. (procedure, universal, 1 repo, draft)
- [The core does not know its extensions](atoms/code/the-core-does-not-know-its-extensions.md): Optional features plug into slots the core offers; core code never names one, stores its fields or checks whether it is on. (rule, universal, 1 repo, draft)
- [Use the API, not another program's data files](atoms/code/use-the-api-not-another-programs-data-files.md): Never write to a file that another program owns, even when that program is closed; go through its API, or ask when it has none. (rule, universal, 1 repo, draft)
- [Users see a plain message, not the raw error](atoms/code/users-see-a-plain-message-not-the-raw-error.md): Never show users a raw exception; pass every caught error through one handler that sorts it by kind and returns a clear message, and log the details. (rule, universal, 1 repo, draft)
- [Validate data where it enters the program](atoms/code/validate-data-where-it-enters.md): Check API responses, parsed JSON, browser storage and user options against a schema or type guard on arrival; never cast them to the expected type. (rule, universal, 3 repos, draft)
- [Write state files atomically](atoms/code/write-state-files-atomically.md): Write a state or config file to a temporary file in the same folder, flush it, then rename it over the old one, so a crash never leaves half a file. (rule, universal, 3 repos, draft)
- [Write the new value after the readers of the old one](atoms/code/write-the-new-value-after-its-readers-are-done.md): When one run both updates a stored value and decides something from the previous one, save the new value in one place, after every reader is done. (rule, universal, 1 repo, draft)
- [Write code a reviewer understands on one reading](atoms/code/written-to-be-read-once.md): Prefer the obvious implementation; code a reviewer has to decode gets a simpler shape or a one-line reason, and comments explain why in plain words. (rule, universal, 1 repo, draft)

## database

- [Aggregate in the database](atoms/database/aggregate-in-the-database.md): Compute counts, sums and averages in a query or a database function; never fetch the rows and add them up in the client. (rule, universal, 1 repo, draft)
- [Classify each migration before promoting it](atoms/database/classify-each-migration-before-promoting.md): Before a production push, label each pending migration expand-only, data-transform, can-fail or destructive in chat, with production row counts. (procedure, universal, 1 repo, draft)
- [Commit a stamped snapshot of the effective schema](atoms/database/commit-a-stamped-schema-snapshot.md): Commit a generated dump of the current schema, stamped with the migrations it was built from, so agents read what is live and staleness is cheap to detect. (rule, universal, 1 repo, draft)
- [Find every function that checks a rule before changing it](atoms/database/find-every-function-that-checks-a-rule.md): When changing an access rule in the database, list every function and policy on that table from the catalog, then mark each updated or left on purpose. (procedure, universal, 1 repo, draft)
- [Keep SQL text static and bind the values](atoms/database/keep-sql-static-and-bind-the-values.md): Never build SQL by concatenating or templating values, names or fragments; keep the text static in the data layer and pass every value as a parameter. (rule, universal, 2 repos, draft)
- [Migration comments state the decision, not the story](atoms/database/migration-comments-state-the-decision.md): A comment in an immutable migration says why the statement is there and what breaks if changed; the discovery story goes in the dev log. (rule, universal, 1 repo, draft)
- [A migration file is immutable once it exists](atoms/database/migrations-are-immutable-once-created.md): Never edit an existing migration file, not even for a typo; put every correction in a new migration. (rule, personal, 2 repos, draft)
- [A migration hardens once another database has run it](atoms/database/migrations-harden-when-another-database-runs-them.md): Edit a migration freely until it reaches a database nobody can rebuild or another machine runs it; after that, fix forward with a new file. (rule, universal, 1 repo, draft)
- [Writes that belong together succeed or fail together](atoms/database/multi-step-writes-are-atomic.md): When one action needs several writes, do them in one transaction, one database function or a cascade; never as separate calls from the client. (rule, universal, 2 repos, draft)
- [Page long lists with a cursor](atoms/database/page-long-lists-with-a-cursor.md): For lists that can grow long, page by the last row seen, on a unique sort order such as `(created_at, id)`, not by a growing offset. (rule, universal, 1 repo, draft)
- [Promote a schema change to production](atoms/database/promote-a-schema-change-to-production.md): Back up and verify, state what each migration does to existing rows, push only the commit CI passed, then compare the live counts with the backup. (procedure, universal, 1 repo, draft)
- [Write a migration and check it from an empty database](atoms/database/write-and-check-a-migration.md): Write the change as a new file, apply it while drafting, then replay the whole chain, test the access rules and regenerate what depends on it. (procedure, universal, 2 repos, draft)

## docs

- [A moved page keeps its old address](atoms/docs/a-moved-page-keeps-its-old-address.md): When moving or renaming a page that has been published, add a redirect or alias from its old address, so that links to it keep working. (rule, universal, 1 repo, draft)
- [Append-only histories are never rewritten](atoms/docs/append-only-histories-are-never-rewritten.md): Name the files that are append-only histories; never delete, truncate or rewrite them, and a cleanup or a stale date is not permission to. (rule, universal, 2 repos, draft)
- [The archive is read only when needed, and edited only with a yes](atoms/docs/archive-is-read-only-when-needed.md): Archived documents are not read to get oriented; open one only when pointed there, and ask before changing anything already archived. (rule, universal, 1 repo, draft)
- [Bring a document up to date with the code](atoms/docs/bring-a-document-up-to-date.md): Given a document, check each claim in it against the code, fix what is wrong or missing, keep the facts that still hold, and report the changes. (procedure, universal, 3 repos, draft)
- [The changelog entry ships with the change](atoms/docs/changelog-entry-ships-with-the-change.md): Add the changelog entry in the step that finishes the change, when it is archived or committed; never claim unfinished work shipped. (rule, universal, 6 repos, draft)
- [A code change updates the reference documentation in the same change](atoms/docs/code-change-updates-its-docs-in-the-same-change.md): A change that alters what the reference says edits the hand-written page in the same change; a staleness check cannot find wrong prose. (rule, universal, 6 repos, draft)
- [What is completed moves to the archive when it is completed](atoms/docs/completed-work-moves-to-the-archive.md): Finished work moves to an archive once the live document says what it decided; only what is open or still in use stays live. (rule, universal, 3 repos, draft)
- [A document describes things as they are now](atoms/docs/describe-the-present-not-the-history.md): When a fact changes, rewrite the sentence that states it; do not leave the old text and append "since then" or "as of" notes. (rule, universal, 2 repos, draft)
- [A dev log holds only what would change a later decision](atoms/docs/dev-log-only-what-changes-a-later-decision.md): The dev log is selective; write an entry only when someone months later would decide worse without it, such as a hazard or a costly mistake. (rule, universal, 1 repo, draft)
- [Document each new environment variable where it is set](atoms/docs/document-each-new-environment-variable.md): A change that adds an environment variable also adds it to the example file, with its default and what it does, and describes it where the code reads it. (rule, universal, 1 repo, draft)
- [Keep a dated decision log, and read it before changing direction](atoms/docs/keep-a-dated-decision-log.md): Record each of the user's decisions as one dated row in a log, and read the log before changing direction, design or scope. (rule, universal, 3 repos, draft)
- [Keep a map of where things are](atoms/docs/keep-a-layout-map.md): Maintain one document with a row per file or folder; read it when looking for something and update its row when something is added, moved or repurposed. (rule, universal, 1 repo, draft)
- [Keep a lessons file, and read it before working in its area](atoms/docs/keep-a-lessons-file.md): Record corrected mistakes and non-obvious pitfalls in one lessons file, as lesson, context, pattern and when it applies; read it before work there. (pattern, universal, 7 repos, draft)
- [Keep deferred bets with their flip criteria](atoms/docs/keep-a-monitor-for-worth-list.md): Record each deliberately deferred option with its baseline and when to revisit it; agents refresh the metrics and raise it in chat, never adopt it. (rule, universal, 2 repos, draft)
- [Keep a list of what was decided not to change](atoms/docs/keep-a-not-doing-list.md): Record each deliberate decision not to change something, with its reason, in one file; check it before proposing a change and cite what it says. (rule, universal, 10 repos, draft)
- [Keep needed work apart from ideas](atoms/docs/keep-needed-work-apart-from-ideas.md): Use two lists: one for fixes and work that must be done, and one for things that would be nice; put a new item in the right one when you write it down. (rule, universal, 2 repos, draft)
- [List the intentional differences from the original](atoms/docs/list-the-intentional-differences.md): When a program reimplements another, keep one document with every deliberate difference, unsupported feature and stub, each with its reason. (rule, universal, 1 repo, draft)
- [Log each session as it happens](atoms/docs/log-each-session-as-it-happens.md): Keep one dated log file per working session with its decisions and milestones; create it at the start, update it as you go, and check it before a commit. (rule, personal, 1 repo, draft)
- [Change the source of a generated file, never the file](atoms/docs/never-hand-edit-generated-files.md): Never edit a generated file by hand; change what it is generated from, run the generator, and have the file's header name both. (rule, universal, 4 repos, draft)
- [One changelog per audience](atoms/docs/one-changelog-per-audience.md): Keep a changelog for people using the product, behavior only, and one for integrators, with contract changes by name and breaking changes marked. (rule, universal, 1 repo, draft)
- [One home per kind of information](atoms/docs/one-home-per-kind-of-information.md): Decide where each kind of fact is written (decisions, measured results, where code lives, status) and write it only there. (rule, universal, 2 repos, draft)
- [Record the lessons of a session](atoms/docs/record-the-lessons-of-a-session.md): At the end of a session, pick the few things that were hard or will come up again, and write each into the document where it will be read. (procedure, universal, 2 repos, draft)
- [Records live in the repo they describe](atoms/docs/records-live-in-the-repo-they-describe.md): When work spans several repos, a piece of work's plan, decisions, status and to-dos go in the repo it changes; only findings about another repo go there. (rule, universal, 1 repo, draft)
- [Recurring chores show when they are due](atoms/docs/recurring-chores-show-when-they-are-due.md): List each maintenance task with its interval, the date it was last done and the date it is next due, and update both dates when you do it. (rule, universal, 1 repo, draft)
- [Restructuring a document moves facts, never drops them](atoms/docs/restructuring-moves-facts-never-drops-them.md): When condensing or reorganizing a document, move every route, setting, limit and caveat to its new place; check the old text against the new before finishing. (rule, universal, 1 repo, draft)
- [Spell out names that are easily confused](atoms/docs/spell-out-names-that-are-easily-confused.md): When two resources have misleading names, put a table in the rules file: each name, what it holds, where it is defined, and the trap in words. (pattern, universal, 1 repo, draft)
- [To-do files hold what is still to do](atoms/docs/todo-files-hold-only-open-work.md): A done to-do item moves to the archive, not ticked in place; what later work needs from it goes into the permanent document it belongs to. (rule, universal, 3 repos, draft)
- [Write up a hard problem while solving it](atoms/docs/write-up-a-hard-problem-while-solving-it.md): Once a problem has taken three attempts, open a document for it and record each attempt, what it showed, and finally the cause and the fix. (rule, universal, 1 repo, draft)

## git

- [Ask the user before a command that touches the index](atoms/git/ask-before-index-commands.md): A pre-tool hook on shell tools that raises the permission prompt for commands that stage, stash or reset. (guard, stack, claude-code, 1 repo, draft)
- [A bulk reformat is its own commit, listed for blame to skip](atoms/git/bulk-reformat-in-its-own-commit.md): Running a formatter across many files is a commit with no other change, and its hash as it lands on main goes into .git-blame-ignore-revs. (rule, universal, 1 repo, draft)
- [Check what is staged each time](atoms/git/check-the-index-each-turn.md): Before any review, commit message or statement about staged changes, run the status commands in that same turn and read the result. (rule, universal, 2 repos, draft)
- [Commit only on an explicit request this turn](atoms/git/commit-only-on-an-explicit-request.md): Never stage, commit, push or open a pull request unless the user asked for that in this turn; a request for a commit message gets text only. (rule, universal, 3 repos, draft)
- [Draft a commit message from the staged changes](atoms/git/draft-a-commit-message-from-the-staged-changes.md): On request, read the staged diff and the recent log, stop at anything secret, and hand over a commit message as text without committing. (procedure, universal, 2 repos, draft)
- [Work on a fork goes on a branch, and is pushed only when asked](atoms/git/fork-work-on-a-branch-push-only-when-asked.md): Changes to a fork of someone else's project go on a branch, never its main branch, in that project's style; push and open pull requests only when the user asks. (rule, universal, 1 repo, draft)
- [Hand work over in the repo's own checkout, one piece at a time](atoms/git/hand-over-in-the-main-checkout.md): Work done in a worktree is brought into the main folder, unstaged and on the branch in progress, one piece after the last is committed. (rule, personal, 1 repo, draft)
- [A tracked hook refuses commits in a clone marked read-only](atoms/git/hook-refuses-writes-in-a-marked-clone.md): Tracked pre-commit and pre-push hooks refuse when a per-clone git config flag marks it read-only; unmarked clones pass, and the machine is never guessed. (guard, universal, 1 repo, draft)
- [Judge the trunk by the remote branch, not local main](atoms/git/judge-trunk-by-the-remote-branch.md): To say how far a branch is from trunk or what to rebase onto, fetch and use origin/main; local main lags because fetch never updates it. (rule, universal, 1 repo, draft)
- [Merge and tag only on the user's word](atoms/git/merge-and-tag-only-on-the-users-word.md): Never merge a pull request or push a tag without the user saying yes for that action; tag only after the full checks have passed. (rule, universal, 1 repo, draft)
- [A new branch tracks itself, never the main branch](atoms/git/new-branch-tracks-itself.md): Create a branch so that its upstream is a branch of the same name, not the main branch. (rule, universal, 1 repo, draft)
- [No agent attribution in commits or pull requests](atoms/git/no-agent-attribution.md): Never add a co-author trailer or any other line that credits the agent to a commit message or a pull request. (rule, personal, 1 repo, draft)
- [Prepare the staged changes for a commit](atoms/git/prepare-the-staged-changes-for-a-commit.md): Before a commit, check the staged changes for lost functionality, bring the changelog and docs up to date, and suggest a version and a message. (procedure, universal, 3 repos, draft)
- [Read a stored file by its exact path](atoms/git/read-a-file-from-the-index-by-its-exact-path.md): In code, read a file from the index with `git cat-file blob ":0:<path>"`, not `git show ":<path>"`, and test with names like `x[1].txt`. (rule, universal, 1 repo, draft)
- [Read the diff before describing it](atoms/git/read-the-diff-before-describing-it.md): Write a commit message or a review from the diff's content, never from file names, a diffstat or recent commit titles. (rule, universal, 3 repos, draft)
- [Refuse a plain move or delete of a tracked file](atoms/git/refuse-plain-move-or-delete-of-tracked-files.md): A pre-tool hook that refuses `mv`, `rm` and their PowerShell forms when the first path is tracked by git. (guard, stack, claude-code, 1 repo, draft)
- [Move tracked files with git mv](atoms/git/rename-tracked-files-with-git-mv.md): Move or rename a tracked file with `git mv`, never a plain `mv`, so that its history follows it. (rule, universal, 1 repo, draft)
- [Small pull requests that stand alone](atoms/git/small-pull-requests-that-stand-alone.md): Split a large change into pull requests that are each useful and correct alone, and mark one that is not finished as a draft. (rule, universal, 1 repo, draft)
- [The user owns the index](atoms/git/user-owns-the-index.md): The agent never stages, unstages or stashes; it leaves changes in the working tree and says which files to stage. (rule, personal, 4 repos, draft)

## meta

- [A guard has tests and a list of what it misses](atoms/meta/a-guard-has-tests-and-listed-limits.md): Keep unit tests beside a hook and a README that states what it asks, what it refuses, its known gaps and how the user can turn it off. (pattern, universal, 2 repos, draft)
- [A rule carries the incident that prompted it](atoms/meta/a-rule-carries-its-incident.md): Follow each rule with a short "Why" that names the specific failure it answers, with the date and what went wrong. (pattern, universal, 1 repo, draft)
- [Carry standing rules over when retiring a doc or skill](atoms/meta/carry-standing-rules-when-retiring-a-doc.md): Before retiring or merging a skill or document, list the standing rules it holds and where each will go, and what you would drop; ask before editing. (rule, universal, 1 repo, draft)
- [Check that the rules still load after changing them](atoms/meta/check-that-the-rules-load.md): After changing rules files, their imports or skill links, check that the agent tool really loads each one; a broken import fails without an error. (rule, universal, 1 repo, draft)
- [Each style rule names an example in the code](atoms/meta/each-style-rule-names-an-example.md): Each style rule names a file or class in the codebase that already follows it, so the reader has a model to copy. (pattern, universal, 1 repo, draft)
- [Enforce by a check what a program can check](atoms/meta/enforce-a-rule-that-text-did-not-hold.md): Write a mechanical check, not a rule, for what a program can judge without knowing intent, and for a rule that text did not hold; name it in the rule. (pattern, universal, 2 repos, draft)
- [Every rule records who made it and when](atoms/meta/every-rule-records-who-and-when.md): Mark each rule with its author and date, and say so plainly when the agent wrote the rule itself. (pattern, universal, 1 repo, draft)
- [Generate each tool's copy from one canonical tree](atoms/meta/generate-tool-copies-from-one-canonical-tree.md): Only when rules need per-tool features an import cannot carry: author in one tool's folder, generate the other's, and fail CI on a stale copy. (pattern, universal, 1 repo, draft)
- [A guard's message says what to do instead](atoms/meta/guard-messages-say-what-to-do-instead.md): A hook's refusal names the hook, the rule it enforces and the action to take instead; it asks the user only for what is the user's to allow. (pattern, universal, 1 repo, draft)
- [Human guides own shared conventions; agent files hold agent rules](atoms/meta/human-guides-own-shared-conventions.md): Development conventions live in the guides people read; the agent's rules files link to them and hold only rules about how the agent works. (pattern, universal, 1 repo, draft)
- [Keep rules short and their reasons in a ledger](atoms/meta/keep-a-rules-ledger.md): Rules stay a few sentences; one ledger entry per rule file records what it prevents, what triggered it and where the detail lives. (pattern, universal, 1 repo, draft)
- [Load key definitions at the start of a session](atoms/meta/load-key-definitions-at-session-start.md): When agents keep guessing the names in a few central files, have a session-start hook print those files, so that every session begins with the real ones. (pattern, stack, claude-code, 1 repo, draft)
- [One rules file, imported by each tool's own file](atoms/meta/one-rules-file-imported-per-tool.md): Keep the project's rules in one tool-neutral file and make each tool's instructions file a short import of it. (pattern, universal, 6 repos, draft)
- [One skills folder, shared by every tool](atoms/meta/one-skills-folder-for-every-tool.md): Keep project skills in one tool-neutral folder in the portable skill format, and point each tool's own skills path at it with a symlink. (pattern, universal, 1 repo, draft)
- [Place each convention by when it must fire](atoms/meta/place-each-convention-by-when-it-must-fire.md): Always-on rules only for what must fire before the agent acts; path-scoped rules for surfaces; skills for procedures; orientation goes in docs. (pattern, universal, 3 repos, draft)
- [The planning tool's config carries the rules for its artifacts](atoms/meta/planning-tool-config-carries-artifact-rules.md): Put rules for proposals, designs and task lists in the planning tool's own config, so they apply when those artifacts are generated. (pattern, stack, openspec, 5 repos, draft)
- [Keep a recipe for each change that crosses layers](atoms/meta/recipes-for-changes-that-cross-layers.md): For a kind of change made again and again through several layers, list in the agent docs every place to edit, in order. (pattern, universal, 2 repos, draft)
- [Review the rules and the dependencies periodically](atoms/meta/review-the-rules-and-dependencies-periodically.md): On a schedule, check that rules, commands and docs still match the codebase, and that dependencies are current and safe to update. (procedure, universal, 2 repos, draft)
- [Rules live in the repo, not in the agent's memory](atoms/meta/rules-live-in-the-repo-not-agent-memory.md): Any rule, decision or fact worth keeping is written into the repo; the agent's private memory may hold a copy, never the only copy. (rule, universal, 6 repos, draft)
- [Share rules between repos from one source](atoms/meta/share-rules-between-repos-from-one-source.md): Keep rules common to several repos in one repo and link them into the others from a manifest; each repo adds its own facts in a separate local file. (pattern, universal, 4 repos, draft)
- [State each rule once, and link to it elsewhere](atoms/meta/state-each-rule-once.md): Before adding a rule, search the existing rules files and guides; if it is there, link to it, and if it is not, write it in one place only. (rule, universal, 3 repos, draft)
- [State how rules limit each other](atoms/meta/state-how-rules-limit-each-other.md): Where two rules pull against each other, say in the rule's text which one yields and how far. (pattern, universal, 1 repo, draft)
- [State the rule, not the incident](atoms/meta/state-the-rule-not-the-incident.md): A rule added after something went wrong states the rule and, if needed, why it holds; leave out dates, counts and the story of the occurrence. (pattern, personal, 1 repo, draft)
- [Topic files imported by the root rules file](atoms/meta/topic-files-imported-by-the-root.md): Move a long topic out of the root rules file into its own file, leaving a one-line pointer and an import; tell tools that cannot import to read each file. (pattern, universal, 1 repo, draft)

## postgres

- [An update policy needs a select policy](atoms/postgres/an-update-policy-needs-a-select-policy.md): A table whose users may update rows also needs a select policy for those rows; without it an update changes nothing and reports no error. (rule, stack, supabase+postgres, 1 repo, draft)
- [Audit columns are stamped by the database](atoms/postgres/audit-columns-are-stamped-by-the-database.md): Columns such as `reviewed_by` are set by a trigger from the signed-in user, and a value the client sends for them is refused or overwritten. (rule, stack, postgres, 1 repo, draft)
- [Check every query when a policy changes](atoms/postgres/check-every-query-when-a-policy-changes.md): Before changing a row-level security policy, find all queries on that table and check each for every role; a hidden row causes no error, only a wrong result. (rule, stack, postgres+supabase, 1 repo, draft)
- [Compare the whole contract when a function replaces a query](atoms/postgres/compare-the-contract-when-a-function-replaces-a-query.md): When moving a query into a database function, compare its columns, filters, input normalization, row counts and cancellation with the old call. (rule, stack, postgres, 1 repo, draft)
- [Grant access in the migration itself](atoms/postgres/grant-access-in-the-migration-itself.md): A migration that creates a table states who may read and write it with explicit grants, and never relies on the database's default privileges. (rule, stack, postgres, 1 repo, draft)
- [Limit which columns a role may change](atoms/postgres/limit-which-columns-a-role-may-change.md): Row-level security decides about rows, not columns; where roles may change different fields, a trigger or a column grant refuses the others. (rule, stack, postgres, 1 repo, draft)
- [Merge duplicates before a stricter unique index](atoms/postgres/merge-duplicates-before-a-stricter-unique-index.md): Before a migration makes a uniqueness rule stricter, such as ignoring case, merge the rows that would now collide, with everything that refers to them. (rule, stack, postgres, 1 repo, draft)
- [One lock target per migration file](atoms/postgres/one-lock-target-per-migration-file.md): A migration that alters an existing table holds only a lock timeout and that one alter; backfills, indexes and validation each go in later files. (rule, stack, postgres, 1 repo, draft)
- [Repeat a partial index's condition in the query](atoms/postgres/repeat-a-partial-indexs-condition-in-the-query.md): To use a partial index, a query must state the index's condition itself; a check hidden inside a function does not count, so comment the repetition. (rule, stack, postgres, 1 repo, draft)
- [Roles that act can write the audit log](atoms/postgres/roles-that-act-can-write-the-audit-log.md): Every role that can take an audited action may add its own entry to the audit log; test it as that role, because a refused entry is easy to miss. (rule, stack, postgres+supabase, 1 repo, draft)
- [Set function options in the definition, never by ALTER](atoms/postgres/set-function-options-in-the-definition.md): Put a function's search_path and other SET options inside CREATE FUNCTION; a later CREATE OR REPLACE drops any option applied by ALTER FUNCTION. (rule, stack, postgres, 2 repos, draft)

## python

- [Every Python definition gets a docstring](atoms/python/docstrings-on-everything.md): Each module, class, function and method the agent writes or edits gets a docstring, including tests, nested helpers and private names. (rule, personal, python, 1 repo, draft)
- [The linter enforces docstrings](atoms/python/lint-enforces-docstrings.md): Turn on the linter's missing-docstring checks in the project's config, and turn off the duplicate checks of any second linter. (guard, stack, python, 1 repo, draft)
- [Run Python in the project's environment](atoms/python/run-python-in-the-projects-environment.md): Run every Python command inside the project's virtual environment, and declare dependencies in pyproject.toml, never by installing into the system. (rule, stack, python, 1 repo, draft)

## rails

- [Partials declare their locals](atoms/rails/partials-declare-their-locals.md): New or substantially changed view partials declare strict locals and get every input from the caller; a partial touched for another task is converted too. (rule, stack, rails, 1 repo, draft)
- [Permitted parameters belong to controllers](atoms/rails/permitted-params-live-in-controllers.md): Keep the list of permitted attributes in the controller with params.expect; share it between controllers through a controller concern, not a model constant. (rule, stack, rails, 1 repo, draft)
- [Let the database do the querying](atoms/rails/query-through-active-record.md): Query through associations and scopes, fetch related rows with one subquery instead of a loop, preload what views render, and keep fixed queries out of loops. (rule, stack, rails, 1 repo, draft)
- [Rules about what a record may hold are model validations](atoms/rails/record-rules-are-model-validations.md): Put rules about valid data in the model, as validations, enums or concerns, so every save path obeys them; keep controllers thin. (rule, stack, rails, 1 repo, draft)

## react

- [Callbacks stay out of effect dependencies](atoms/react/callbacks-stay-out-of-effect-dependencies.md): A hook that takes a callback or an options object keeps the latest one in a ref; as an effect dependency it would rerun the effect on every render. (rule, stack, react, 1 repo, draft)
- [Error boundaries at the page, the section and the list item](atoms/react/error-boundaries-at-page-section-and-item.md): Wrap routes, major sections and repeated items in error boundaries, so that one bad record costs one card and not the page. (rule, stack, react, 1 repo, draft)
- [Memoize only after measuring](atoms/react/memoize-only-after-measuring.md): Add `memo`, `useMemo` or `useCallback` when the profiler shows a slow render they fix, not as a habit; the React compiler already does most of it. (rule, stack, react, 1 repo, draft)
- [Rapid handlers read the latest state](atoms/react/rapid-handlers-read-the-latest-state.md): A handler that can fire again before the next render computes from the latest state through a reducer or an updater function, not from the render's copy. (rule, stack, react, 1 repo, draft)
- [Server data stays out of the UI store](atoms/react/server-state-stays-out-of-the-ui-store.md): Keep fetched data in the query cache only, shareable view state in the URL, and just interface state in the client store; never copy one into another. (rule, stack, react, 2 repos, draft)
- [Subscribe to the part of the store you show](atoms/react/subscribe-to-the-part-of-the-store-you-show.md): A component reads the client store through its hook with a selector for the fields it shows, never the whole store and never a one-off read. (rule, stack, react, 1 repo, draft)

## review

- [A review request means report and stop](atoms/review/a-review-request-means-report-and-stop.md): Asked to review, triage or suggest refactorings, return the findings and change nothing; the user decides which ones to act on. (rule, universal, 3 repos, draft)
- [Ask for the premises a verdict rests on; do not assume them](atoms/review/ask-for-premises-before-judging.md): Before a review or design verdict, list the facts it depends on (who uses it, scale, lifetime); ask about each one not stated instead of assuming it. (rule, universal, 1 repo, draft)
- [Ask whether it is worth doing](atoms/review/ask-whether-it-is-worth-doing.md): Give a pragmatic engineer's verdict on a plan or a change: does it make sense, is it worth the time, and is there a simpler way. (procedure, universal, 1 repo, draft)
- [Audit the code against the documented patterns](atoms/review/audit-the-code-against-the-documented-patterns.md): On request, check every source file against the project's written patterns and lessons, and report each deviation with its place and its harm. (procedure, universal, 1 repo, draft)
- [Review the whole codebase and its direction](atoms/review/check-the-whole-codebase-and-its-direction.md): On request, review the entire codebase for real problems, compare the documents with reality, and write one dated, prioritized report. (procedure, universal, 3 repos, draft)
- [A review leads with its findings, most severe first](atoms/review/findings-first-by-severity.md): Report actionable findings first, ordered by severity, with file and line; if there are none, say so and describe what was checked. (rule, universal, 2 repos, draft)
- [Keep a list of accepted risks and leave them out of reviews](atoms/review/keep-a-list-of-accepted-risks.md): Record each known problem that was judged acceptable, with the reason and the date, so that later reviews do not report it again. (rule, universal, 1 repo, draft)
- [A pull request that changes what users see carries screenshots](atoms/review/pr-screenshots-for-visible-changes.md): For a visible change, capture before/after pairs against the merge-base, put them in the pull request without committing images, or state "No UI changes". (procedure, universal, 1 repo, draft)
- [Rate each item of a document for priority](atoms/review/rate-each-item-for-priority.md): Go through a list of findings or recommendations as a pragmatic engineer and put a priority, with a short reason where useful, on each item's heading. (procedure, universal, 5 repos, draft)
- ["Review changes" means the repo the session is working in](atoms/review/review-the-repo-in-session-not-the-open-file.md): A review request refers to the repo the conversation has been working in, not the one whose file the editor happens to show; when in doubt, ask. (rule, universal, 2 repos, draft)
- [Review the session's own changes](atoms/review/review-the-sessions-own-changes.md): At the end of a session, reread the whole diff for bugs, lost functionality and leftovers, run type check, lint and format, and report with a verdict. (procedure, universal, 10 repos, draft)
- [A named panel of reviewers, role-played inline](atoms/review/role-played-review-panel.md): Define "the panel" as a fixed set of reviewer roles the agent plays itself, and give its view and recommendation with every decision put to the user. (rule, personal, 4 repos, draft)
- [Triage a list of findings before fixing any](atoms/review/triage-findings-before-fixing-them.md): Check each review finding against the code, decide fix now, skip or backlog with a one-line reason, and end with the smallest useful follow-up. (procedure, universal, 1 repo, draft)
- [Verify a finding before reporting or fixing it](atoms/review/verify-a-finding-before-reporting-or-fixing-it.md): Treat a review finding as a hypothesis: read the code around it, look for a guard that already handles it, and reproduce it with a test before fixing it. (rule, universal, 3 repos, draft)

## safety

- [A taken port is not permission to stop things](atoms/safety/a-conflict-is-not-permission-to-stop-things.md): When a port is taken or several servers are running, find out exactly what holds it and report it; do not stop, retry or start another instance. (rule, universal, 1 repo, draft)
- [A hook's refusal is not an error to work around](atoms/safety/a-hook-refusal-is-not-an-error-to-work-around.md): When a hook or a permission refuses an action, do what its message says; do not look for another route to the same end. (rule, universal, 2 repos, draft)
- [A pre-push hook scans for secrets](atoms/safety/a-pre-push-hook-scans-for-secrets.md): A versioned pre-push hook scans the commits being pushed for secrets, refuses the push if it finds one, and refuses it too if the scanner is missing. (guard, universal, 1 repo, draft)
- [A yes covers one action](atoms/safety/a-yes-covers-one-action.md): Permission given for one command or one task does not carry over to the next one of the same kind. (rule, universal, 3 repos, draft)
- [Anonymize a log before reading it](atoms/safety/anonymize-a-log-before-reading-it.md): When a log from a real system holds addresses, host names or other private data, run the project's anonymizer first and read only its output. (rule, universal, 1 repo, draft)
- [Cap the memory of a run that can exhaust the machine](atoms/safety/cap-the-memory-of-risky-runs.md): Start a tool known to use memory without bound under a hard limit, such as ulimit -v, so that it stops by itself instead of freezing the machine. (rule, universal, 2 repos, draft)
- [Change one production setting, not the whole configuration](atoms/safety/change-one-production-setting-not-the-whole-config.md): To change one setting of a hosted service, set that one through its dashboard or API; never push a local configuration file that carries the rest. (rule, universal, 1 repo, draft)
- [Check for other sessions before resetting shared state](atoms/safety/check-other-sessions-before-resetting-shared-state.md): Before resetting a resource other sessions may use (a database copy, a comparison server, a worktree), check for active sessions and ask. (rule, universal, 2 repos, draft)
- [Check the path before a recursive delete](atoms/safety/check-the-path-before-a-recursive-delete.md): Before deleting a folder tree, check that the path is not empty, not the root, not a link, and exactly the folder you expect; else stop. (rule, universal, 1 repo, draft)
- [The deploy job builds only the commit CI passed](atoms/safety/deploy-only-the-commit-ci-passed.md): The deploy workflow starts from a completed CI run, only if it succeeded, checks out that run's commit, and never cancels a deploy in progress. (guard, stack, github-actions, 1 repo, draft)
- [Destructive test helpers check the database name first](atoms/safety/destructive-test-helpers-check-the-database-name.md): A test helper that truncates or resets refuses any database whose name is not on a test-name allowlist, checked on connecting and again before the wipe. (guard, universal, 2 repos, draft)
- [A helper script is tried alone first and never retries without a limit](atoms/safety/helper-scripts-bounded-retries.md): A script the agent writes to run beside a check is first run by itself, and it caps its retries, above all its logins. (rule, universal, 1 repo, draft)
- [Live tests write only to the test account](atoms/safety/live-tests-use-only-the-test-account.md): Every script or test that writes to a real service runs as a dedicated test account, and checks the account it is signed in to before its first write. (rule, universal, 1 repo, draft)
- [Mask local paths at the moment output is recorded](atoms/safety/mask-local-paths-when-recording-output.md): The tools that record expected output replace the machine's local folder with a placeholder before writing, so no path reaches a fixture. (guard, universal, 1 repo, draft)
- [Name the production database, even when it is local](atoms/safety/name-the-production-database-even-when-it-is-local.md): State by name which database is production; never run a test suite against it, and check the connection variables before any test command. (rule, universal, 2 repos, draft)
- [Never discard working-tree changes you did not make](atoms/safety/never-discard-changes-you-did-not-make.md): Do not checkout, restore, reset or overwrite changes you did not make this turn; they are usually another session's work. Revert only on request. (rule, universal, 1 repo, draft)
- [No run on the user's machine that can interrupt the user](atoms/safety/no-runs-that-interrupt-the-user.md): Do not start a run on the user's machine that can raise a system dialog, open a window or take focus; try one case first. (rule, universal, 1 repo, draft)
- [Scan for secrets before finishing or committing](atoms/safety/no-secrets-get-committed.md): Before finishing a change, and again before a commit or pull request, run the secret-scan skill; never stage or commit a secret, even when told to commit all. (rule, universal, 1 repo, draft)
- [Nothing private, personal or secret goes into the repo](atoms/safety/nothing-private-in-the-repo.md): No full local paths, machine names, network shares, tokens or passwords in committed files, recorded outputs or commit messages; use placeholders. (rule, universal, 3 repos, draft)
- [One writable checkout per branch](atoms/safety/one-writable-checkout-per-branch.md): When a repo is cloned on two machines, edit and commit in one; the other only reports findings, so two writers cannot silently diverge. (rule, universal, 1 repo, draft)
- [Keep private project notes in a private repo beside the public one](atoms/safety/private-notes-in-a-sibling-private-repo.md): Notes that need version control but must never be public go in a separate private repo, not in an ignored file or in history to be stripped later. (pattern, universal, 1 repo, draft)
- [Promote only a commit that CI passed](atoms/safety/promote-only-a-tip-ci-passed.md): Push to production only from the exact commit a CI run passed, with no commits since; a green run on an older commit does not count. (rule, universal, 1 repo, draft)
- [A reference clone is read-only](atoms/safety/reference-clones-are-read-only.md): A clone kept beside the project as a reference or a fixed comparison target is never modified; notes about it go in this project. (rule, universal, 2 repos, draft)
- [Refuse writes into a read-only folder](atoms/safety/refuse-writes-to-read-only-paths.md): A pre-tool hook on Write and Edit that refuses any file whose resolved path lies under a folder declared read-only. (guard, stack, claude-code, 2 repos, draft)
- [Scan files from CI before they enter the repo](atoms/safety/scan-ci-output-before-it-enters-the-repo.md): Before applying files a CI run produced, refuse any that hold the runner's paths, host name or account; apply without staging. (guard, universal, 1 repo, draft)
- [Scan release artifacts before publishing them](atoms/safety/scan-release-artifacts-before-publishing.md): Build the release files as a candidate that publishes nothing, then scan each for private paths and license problems before the tag is pushed. (rule, universal, 1 repo, draft)
- [Scan the diff and the staged paths for secrets before finishing](atoms/safety/scan-the-diff-for-secrets-before-committing.md): Before finishing or committing, grep the working diff and review every staged path for keys and tokens; never stage a secret, even when told to commit all. (procedure, universal, 1 repo, draft)
- [Scan tracked files for private paths](atoms/safety/scan-tracked-files-for-private-paths.md): A script that flags local paths, home folders, temp folders and network shares in tracked files; run it on every change. (guard, universal, 1 repo, draft)
- [Try writing commands on a clone of the live data first](atoms/safety/try-writing-commands-on-a-clone-first.md): While finding out whether a command that writes does the right thing, run it on a clone of the live data; ask before the result goes into the real one. (rule, universal, 1 repo, draft)
- [Verify the backup on disk before a production change](atoms/safety/verify-the-backup-on-disk-before-a-production-change.md): Before a risky production change, run the backup yourself, check the files exist and are not empty, then compare row counts after the change. (procedure, universal, 2 repos, draft)

## sourcing

- [What the agent wrote is not the user's ruling](atoms/sourcing/agent-text-is-not-a-user-ruling.md): Before citing a record as a reason, check who decided it and that it is current; the agent's own earlier recommendation is never "what was decided". (rule, universal, 2 repos, draft)
- [Check that a dependency is maintained before adding it](atoms/sourcing/check-maintenance-before-adding-a-dependency.md): Before adding or recommending a package, look up its last release, its activity and its use; prefer the platform's own API, and write down any exception. (rule, universal, 2 repos, draft)
- [Check outside facts that a recommendation rests on](atoms/sourcing/check-outside-facts-in-their-source.md): A claim about another language, library, tool or standard that is given as a reason is checked in its documentation or source, with the source named. (rule, universal, 5 repos, draft)
- [Say for each outside project what may be taken from it](atoms/sourcing/classify-outside-code-by-what-may-be-taken.md): List each outside codebase the project touches with a tier (reference only, small pieces, or a fork contributed back) and the license reason for it. (rule, universal, 1 repo, draft)
- [Check dependency licenses in CI](atoms/sourcing/dependency-license-policy-in-ci.md): A dependency checker in CI refuses a dependency whose license the project's policy excludes. (guard, universal, 1 repo, draft)
- [When a rule stands in the way, follow it and ask](atoms/sourcing/follow-the-rule-and-ask-when-it-is-in-the-way.md): When a rule conflicts with what the user now asks or with the better design, keep to it, raise it, and do the work both answers share. (rule, universal, 1 repo, draft)
- [Reproduce a mechanism before asserting it](atoms/sourcing/reproduce-a-mechanism-before-asserting-it.md): Before a doc, decision record or comment names why something happens, reproduce it; if you cannot, write what was observed and call the cause unsettled. (rule, universal, 1 repo, draft)

## supabase

- [A write confirms the row it changed](atoms/supabase/a-write-confirms-the-row-it-changed.md): Ask each update, insert or delete to return the affected row, and treat "no row" as a failure; without that, a write that matched nothing looks fine. (rule, stack, supabase, 1 repo, draft)
- [Ask the server who the user is before sensitive work](atoms/supabase/ask-the-server-who-the-user-is-before-sensitive-work.md): Use the locally stored session only to show the interface; before a sensitive action, have the auth server confirm the user. (rule, stack, supabase+web, 1 repo, draft)
- [Give each subscription its own name and watch its status](atoms/supabase/each-subscription-has-a-name-and-a-watched-status.md): Each component instance opens its realtime channel under a unique name, watches its status, and removes the channel on unmount. (rule, stack, supabase, 1 repo, draft)
- [Write row-level security policies that stay fast](atoms/supabase/fast-row-level-security-policies.md): Index the columns policies use, wrap `auth.uid()` in a select, and move a check over three or more tables into a security definer function. (rule, stack, supabase+postgres, 3 repos, draft)
- [Never authorize from data the user can edit](atoms/supabase/never-authorize-from-data-the-user-can-edit.md): Access rules read roles from server-controlled data such as `app_metadata` or a table, never from `user_metadata`, which users can change. (rule, stack, supabase+postgres, 1 repo, draft)
- [Escape and quote user input in PostgREST filters](atoms/supabase/quote-values-in-postgrest-filters.md): In `.or()` filter strings, escape LIKE wildcards in user input and wrap the value in double quotes; a bare comma would start a new condition. (rule, stack, supabase, 3 repos, draft)
- [Row-level security on every exposed table](atoms/supabase/row-level-security-on-every-exposed-table.md): Turn on row-level security for each table in a schema the API exposes, in the migration that creates it, and test its policies as each kind of user. (rule, stack, supabase, 3 repos, draft)
- [The service key never reaches a client](atoms/supabase/the-service-key-never-reaches-a-client.md): Ship only the publishable key in a browser, app or extension; the service key passes every access rule and stays on the server. (rule, stack, supabase, 2 repos, draft)

## testing

- [A fake command answers every call](atoms/testing/a-fake-command-answers-every-call.md): A stand-in for a command line tool handles each form in which the code calls it, prints the real output format, and fails loudly on any other call. (rule, universal, 1 repo, draft)
- [A fix lands with a test that fails without it](atoms/testing/a-fix-lands-with-a-test-that-fails-without-it.md): Every bug fix comes with a test that was run against the code before the fix and failed there; a test that passes on broken code does not count. (rule, universal, 1 repo, draft)
- [A test that cannot load its code fails](atoms/testing/a-test-that-cannot-load-its-code-fails.md): Never hide a failure to load the code under test in a helper or setup step; the test must fail with that error instead of passing without running it. (rule, universal, 1 repo, draft)
- [Run fake timers to the end and assert the outcome](atoms/testing/assert-outcomes-not-timer-steps.md): In tests of retries, backoff or polling, run all fake timers and assert the final result, not a sequence of exact timer advances. (rule, stack, javascript+typescript, 1 repo, draft)
- [Assert async errors so that the test cannot pass silently](atoms/testing/assert-rejections-so-they-cannot-pass-silently.md): Test an expected async error with `rejects.toThrow`, never with assertions inside a bare catch block, which pass when nothing is thrown. (rule, stack, javascript+typescript, 2 repos, draft)
- [An automated accessibility check in component and page tests](atoms/testing/axe-check-in-component-and-page-tests.md): Every new component or page test runs an axe scan on the loaded state and the right root; a disabled rule carries a TODO that says what to fix. (guard, stack, react, 1 repo, draft)
- [Benchmark with interleaved runs on one machine](atoms/testing/benchmark-with-interleaved-runs.md): Compare performance by alternating before and after runs on the same machine and comparing medians; never compare timings across machines or sequential batches. (rule, universal, 1 repo, draft)
- [A check of a flow performs its key action](atoms/testing/checks-perform-the-key-action.md): An end-to-end test or manual check of a changed flow carries out the action that matters (save, share, import, rate), not only opening its dialog. (rule, universal, 2 repos, draft)
- [A clean-machine check when packaging changed](atoms/testing/clean-machine-check-when-packaging-changed.md): Before a release, install and run the candidate on a clean machine, but only when packaging, install or download code changed. (rule, universal, 1 repo, draft)
- [Compare a branch with its base on screen](atoms/testing/compare-a-branch-with-its-base-on-screen.md): Find the screens a branch affects, run the base version beside the current one, and capture the same states in both for a before and after report. (procedure, stack, web, 1 repo, draft)
- [Compare versions side by side, not by switching files in place](atoms/testing/compare-versions-side-by-side-not-in-place.md): To compare old and new behavior, run the old version as a second instance with its own worktree and data; never swap files in the working tree. (rule, universal, 1 repo, draft)
- [Compare with the old version before calling it a regression](atoms/testing/compare-with-the-old-version-before-calling-it-a-regression.md): When behavior differs from what a scenario expects, replay it on an earlier version first; classify it as regression, old defect or wrong expectation. (rule, universal, 1 repo, draft)
- [Concurrent test runs share no writable state](atoms/testing/concurrent-runs-share-no-writable-state.md): Before starting a suite, check for runs already going; never run two against the same database or output folders; wait, or give the second its own. (rule, universal, 2 repos, draft)
- [Confirm a red before blaming the code](atoms/testing/confirm-a-red-before-blaming-the-code.md): Before blaming the code for a test failure, rerun it alone, then with its neighbors; one that passes alone and did not crash gets a one-line report. (rule, universal, 3 repos, draft)
- [Cover a change with the right tests](atoms/testing/cover-a-change-with-the-right-tests.md): For changed or selected code, find the existing tests, decide whether new ones are warranted, write them in the project's style, and run them. (procedure, universal, 1 repo, draft)
- [Development runs use a scratch store](atoms/testing/development-runs-use-a-scratch-store.md): When a tool keeps user data in a fixed place, give it an option for another place, and point every development and test run at a scratch store. (rule, universal, 1 repo, draft)
- [Do not weaken the product to make a test pass](atoms/testing/do-not-weaken-the-product-to-pass-a-test.md): Never drop validation, a required field, an accessibility attribute or a safeguard so that a test passes; fix the test, or the real defect it found. (rule, universal, 4 repos, draft)
- [A drift check reads both sides](atoms/testing/drift-checks-read-both-sides.md): When two layers must list the same ids, the check parses both real sources and compares them; a test that restates one side's list proves nothing. (guard, universal, 1 repo, draft)
- [Each test sets up its own state](atoms/testing/each-test-sets-up-its-own-state.md): A test covers one feature, passes alone and in any order, and prepares and cleans up its own environment in the setup and teardown hooks. (rule, universal, 2 repos, draft)
- [A known environment fault is reported as "not tested"](atoms/testing/environment-failure-is-not-a-product-failure.md): When a check fails for a known fault of the environment, report it as not tested, never as a fault of the program, and do not troubleshoot the environment. (rule, universal, 2 repos, draft)
- [Every test run has a timeout](atoms/testing/every-test-run-has-a-timeout.md): Run tests with a time limit so that a hang ends by itself, and treat a test that nears the limit as a finding: find out why, then fix, split or tag it. (rule, universal, 1 repo, draft)
- [Find elements the way a user does](atoms/testing/find-elements-the-way-a-user-does.md): UI tests find elements by role and name, then by label or text; a test id is the last resort, and CSS classes are never used. (rule, stack, web, 1 repo, draft)
- [Find the cause behind many skips](atoms/testing/find-the-cause-behind-many-skips.md): When many tests are skipped in one run, group them by reason before calling the run green; one failed sign-in or missing setting usually explains most. (rule, universal, 1 repo, draft)
- [Fix failing tests one at a time](atoms/testing/fix-failing-tests-one-at-a-time.md): With several tests failing, fix one, run it, and only then take the next; do not change several tests or fixes in one step. (rule, universal, 2 repos, draft)
- [Fix only the mutants that show a real gap](atoms/testing/fix-only-mutants-that-show-a-real-gap.md): Add a test for a surviving mutant when it shows wrong behavior no test would catch; leave equivalent mutants and defensive code, and do not chase the score. (rule, universal, 1 repo, draft)
- [Focused tests fail lint](atoms/testing/focused-tests-fail-lint.md): Lint fails on a test focus marker left in the code (such as `.only` or `fit`), so a debugging run cannot silently shrink the suite to a few tests. (guard, universal, 1 repo, draft)
- [A fresh query client for each test](atoms/testing/fresh-query-client-per-test.md): Give each test its own query client with retries off, so that no answer leaks between tests and an error shows at once. (rule, stack, tanstack-query, 1 repo, draft)
- [Golden files change only on purpose](atoms/testing/golden-files-change-only-on-purpose.md): Regenerate stored expected output only for a change meant to alter it, read the whole diff, and say in the change why the output differs. (rule, universal, 2 repos, draft)
- [Guard code that changes no result with a structural check](atoms/testing/guard-non-behavioral-code-structurally.md): Code that exists for speed or safety but changes no output, such as an index-reaching predicate, needs a check that it is present and a comment why. (rule, universal, 1 repo, draft)
- [Heavy runs go off the workstation](atoms/testing/heavy-runs-off-the-workstation.md): Run a whole suite on a separate machine or runner, not on the machine the user is working at; ask first if it cannot be done there. (rule, universal, 1 repo, draft)
- [Keep a table from code to its tests](atoms/testing/keep-a-code-to-test-table.md): Maintain one table that says which tests cover which part of the code; use it to pick the tests to run, and update it when either side moves. (rule, universal, 1 repo, draft)
- [Keep manual test scenarios mapped to the code they exercise](atoms/testing/keep-manual-scenarios-mapped-to-code.md): Each manual scenario lists the paths it exercises and when it last ran; a script reports what is due, and the agent runs due scenarios. (rule, universal, 2 repos, draft)
- [Large runs go once, at the end of a change](atoms/testing/large-runs-once-at-the-end-of-a-change.md): Check each step with fast targeted tests, run the large suite once at the end, size each run to the change, and do not repeat what just ran. (rule, universal, 1 repo, draft)
- [Tests against a live outside API are scheduled and do not block](atoms/testing/live-api-tests-are-scheduled-and-do-not-block.md): Tests that call an outside service run on a schedule, and in pull requests only as a job that cannot fail the build. (guard, universal, 1 repo, draft)
- [Look at every screenshot you cite](atoms/testing/look-at-every-screenshot-you-cite.md): Capturing a screenshot is not verifying it; open and inspect each image before claiming states match or differ, and report what you saw. (rule, universal, 1 repo, draft)
- [Manual checklists are a regression suite](atoms/testing/manual-checklists-are-a-regression-suite.md): Never remove a manual checklist row because an automated test covers it; record that on the row. Change or remove it only when the feature changes. (rule, universal, 1 repo, draft)
- [Mark tests that disturb the user, and skip them on the workstation](atoms/testing/mark-and-skip-tests-that-disturb-the-user.md): A test that opens a port, uses the clipboard or similar carries a marker; the runner skips it on the user's machine unless an opt-in variable is set. (guard, universal, 1 repo, draft)
- [Mark slow tests and leave them out of quick runs](atoms/testing/mark-slow-tests-and-leave-them-out-of-quick-runs.md): Mark each slow test with the runner's own marker and leave marked tests out of the default run; look for the cause of the slowness before marking. (rule, universal, 2 repos, draft)
- [Match the state before comparing screenshots](atoms/testing/match-state-before-comparing-screenshots.md): Before and after captures share viewport, sign-in, data, tabs and scroll, taken once the page settles; recapture mismatches before blaming the change. (rule, universal, 1 repo, draft)
- [Mock only the part you replace](atoms/testing/mock-only-the-part-you-replace.md): When mocking a module, load the real one and override just the functions the test must control, so that the rest behaves as it does in production. (rule, stack, vitest+jest, 1 repo, draft)
- [Mock the host API in one setup file](atoms/testing/mock-the-host-api-in-one-setup-file.md): Mock the whole host API your code uses (`chrome.*`, an editor's API) in one shared setup file, and reset it before each test. (rule, stack, browser-extension+plugins, 2 repos, draft)
- [Mocks match the shape of what they replace](atoms/testing/mocks-match-the-real-shape.md): Before mocking a query, hook or module, read the real one and return the same names and fields; complete it from a typed factory, not a partial guess. (rule, universal, 2 repos, draft)
- [Mocks return a fresh object per call](atoms/testing/mocks-return-a-fresh-object-per-call.md): A mocked fetch returns a new object on every call, never one shared reference, so a test cannot pass because the code mutated what it read. (rule, universal, 1 repo, draft)
- [A mutation-score floor in CI](atoms/testing/mutation-score-floor-in-ci.md): A CI job runs full mutation testing on a schedule or trigger and fails when the score drops below a threshold that is raised as the score improves. (guard, universal, 1 repo, draft)
- [Mutation testing runs incrementally](atoms/testing/mutation-testing-runs-incrementally.md): Run mutation testing only on what changed, against the remote main branch, keeping the incremental cache; a full run only for a first baseline, and say so. (rule, universal, 5 repos, draft)
- [Mutation testing stays on the local machine](atoms/testing/mutation-testing-stays-out-of-ci.md): Run mutation testing locally and incrementally only; never add a CI workflow or job that runs it. (rule, personal, 1 repo, draft)
- [Never overwrite evidence](atoms/testing/never-overwrite-evidence.md): Each capture gets a fresh file name; never overwrite an earlier capture or delete the only half of a before/after pair; annotate copies, not originals. (rule, universal, 1 repo, draft)
- [Never weaken a check to make it pass](atoms/testing/never-weaken-a-check-to-make-it-pass.md): When a test, property, scenario or visual comparison fails, fix the code or report the gap; never edit, loosen or mask the check so the new behavior passes. (rule, universal, 4 repos, draft)
- [New logic ships with its test, in the same pull request](atoms/testing/new-logic-ships-with-its-test.md): New or materially changed logic in the strict areas gets a unit test in the same pull request; elsewhere, add tests for real behavior changes only. (rule, universal, 3 repos, draft)
- [No heavy work beside a run that has timeouts](atoms/testing/no-heavy-work-beside-a-timed-run.md): While the full suite runs, keep other runs on the same machine small, and hand files over without the quick suite, saying that it has not run. (rule, universal, 1 repo, draft)
- [No snapshots of whole components](atoms/testing/no-snapshots-of-components.md): Do not snapshot a rendered component; assert the text, roles and behavior that matter, and keep snapshots for small data structures. (rule, stack, react+vue, 1 repo, draft)
- [No snapshot tests of live API responses](atoms/testing/no-snapshots-of-live-responses.md): Do not snapshot responses from a service you do not control; test the parser on fixtures and check live responses against a schema. (rule, universal, 1 repo, draft)
- [No .ts and .tsx test files of the same name side by side](atoms/testing/no-ts-and-tsx-tests-of-the-same-name.md): Never create `foo.test.tsx` beside `foo.test.ts`; the resolver takes the `.ts` file, and the other is hidden from the compiler and the linter. (rule, stack, typescript, 1 repo, draft)
- [Noisy timings report, exact sizes block](atoms/testing/noisy-timings-report-exact-sizes-block.md): Let a benchmark that varies report without failing the build, and an exact value such as bundle size block; a timing blocks only as a median far over its limit. (rule, universal, 2 repos, draft)
- [Offer the user a signed-in view of the change](atoms/testing/offer-a-signed-in-view-of-the-change.md): After a visible change, offer to open the exact page in the user's own browser, already signed in; never a bare URL or a headless agent browser. (rule, stack, web, 1 repo, draft)
- [Prepare browser tests through the API](atoms/testing/prepare-browser-tests-through-the-api.md): In a browser test, create the data through the API and use the interface only for what the test is about; find elements by a stable attribute. (rule, stack, web, 1 repo, draft)
- [Property-based tests for pure code with a crisp invariant](atoms/testing/property-tests-for-crisp-invariants.md): A pure function with a clear invariant (round trip, aggregation, ordering) gets a property test; each shrunk failure is pinned as an example. (rule, universal, 3 repos, draft)
- [Prove a new check can fail](atoms/testing/prove-a-new-check-can-fail.md): After writing a property, a visual comparison or another check, temporarily break the code it guards and confirm it fails, then restore the code. (rule, universal, 3 repos, draft)
- [Prove the system is idle before asserting that nothing happened](atoms/testing/prove-idle-before-asserting-nothing-happened.md): Before asserting that something did not happen, wait until the system reports no pending work, or until a later marker event has arrived; never a sleep. (rule, universal, 1 repo, draft)
- [Prove a user-visible change with screenshots](atoms/testing/prove-ui-changes-with-screenshots.md): For any change a user can see, drive the app in a real browser and capture screenshots as proof; never substitute a description or memory of how it looks. (rule, stack, web, 3 repos, draft)
- [Read a run's output from its log](atoms/testing/read-the-log-never-rerun-to-read.md): Send a run's output to a log and read the result there; never start the run again in order to see it. (rule, universal, 2 repos, draft)
- [Record only the coverage actually run](atoms/testing/record-only-the-coverage-actually-run.md): Mark a check as run only if you ran it; say what it covered, keep its real time, label simulated results, never call a partial pass full. (rule, universal, 2 repos, draft)
- [Reinstall locked dependencies before reporting a blocker](atoms/testing/reinstall-locked-dependencies-before-reporting-a-blocker.md): If tests cannot start because a native dependency is missing, reinstall from the lockfile in the existing environment and retry before reporting. (rule, universal, 1 repo, draft)
- [Put each fixed bug back and require its test to fail](atoms/testing/reintroduce-each-fixed-bug-in-ci.md): A script puts each shipped defect back into the source, runs the test that guards it and fails if the test still passes; it runs in CI on every push. (guard, universal, 1 repo, draft)
- [Rerun outside the sandbox before saying tests could not run](atoms/testing/rerun-outside-the-sandbox-before-giving-up.md): When a sandbox blocks a test run, request the permission it needs and run it again, before reporting that the tests could not be run. (rule, universal, 1 repo, draft)
- [Reset module-level singletons between tests](atoms/testing/reset-module-singletons-between-tests.md): Give each module that keeps a connection, client or cache at module level a reset helper, and call it after each test. (rule, universal, 2 repos, draft)
- [Review the tests you changed](atoms/testing/review-the-tests-you-changed.md): After changing tests, mocks or fixtures, check them against the testing guide, look for slow ones, and rerun everything that uses them. (procedure, universal, 2 repos, draft)
- [Run the commit hook's checks yourself before handing over](atoms/testing/run-the-commit-hook-checks-before-handing-over.md): Before finishing, run the linters and format checks the pre-commit hook would run on the files you changed; do not leave them for the commit to catch. (rule, universal, 2 repos, draft)
- [Run the manual scenarios that are due](atoms/testing/run-the-manual-scenarios-that-are-due.md): List the manual scenarios whose code changed since their last run, agree on a sample, drive each to its end, and record only what was covered. (procedure, universal, 2 repos, draft)
- [Sample browser checks per batch; sweep only before claiming full coverage](atoms/testing/sample-browser-checks-per-batch.md): Check a representative sample of affected flows per batch, with success and error paths; ask before big sweeps, and skip what is already verified. (rule, stack, web, 1 repo, draft)
- [Screenshot tests capture only what the fixture controls](atoms/testing/screenshot-tests-capture-only-fixture-controlled-content.md): A pixel comparison excludes data others change; check that behaviorally, and update baselines only for affected tests, inspecting each. (rule, universal, 1 repo, draft)
- [Set and verify the test environment before loading fixtures](atoms/testing/set-and-verify-the-test-environment-before-fixtures.md): A one-off script that loads test fixtures sets the test environment explicitly and checks it took effect, because the shell may default to development. (rule, universal, 1 repo, draft)
- [A shared fixture pins a contract between two languages](atoms/testing/shared-fixture-for-cross-language-contracts.md): When code in two languages must agree on a format, check in one fixture that both test suites read; changing either side then fails one of them. (rule, universal, 1 repo, draft)
- [Sign-up tests use inboxes that exist](atoms/testing/signup-tests-use-inboxes-that-exist.md): Test e-mail goes to a local mail catcher or to an inbox that can receive it; without either the test skips, and never uses a made-up address. (rule, universal, 1 repo, draft)
- [Skip and say so when the test service is missing](atoms/testing/skip-and-say-so-when-the-test-service-is-missing.md): When a test needs a database or service that is not configured, skip it and tell the user; never look for another instance to point it at. (rule, universal, 1 repo, draft)
- [Smoke-test the running app after a dependency bump](atoms/testing/smoke-test-the-app-after-a-dependency-bump.md): After updating dependencies, start the app, sign in, watch the browser console for new errors and exercise what the bump touches, before committing. (rule, stack, web, 1 repo, draft)
- [Test against a saved copy of a website](atoms/testing/test-against-a-saved-copy-of-a-website.md): When a test needs a real web page, save a copy of the page and serve it from a local address; do not load the live site. (rule, universal, 1 repo, draft)
- [Test at the layer that can see the behavior](atoms/testing/test-at-the-layer-that-can-see-the-behavior.md): Behavior a simulated DOM cannot run (layout, scrolling, observers, focus traps) needs a real-browser test; a cosmetic style tweak needs no new one. (rule, stack, web, 1 repo, draft)
- [Test device output through a recording backend](atoms/testing/test-device-output-through-a-recording-backend.md): Put drawing, sound or other device output behind a narrow interface with a second implementation that only records the calls, and test against that. (rule, universal, 1 repo, draft)
- [Test each side of a compound condition](atoms/testing/test-each-side-of-a-compound-condition.md): For a condition such as `a && b`, add one case where only `a` holds and one where only `b` holds; otherwise swapping `&&` for `||` goes unnoticed. (rule, universal, 1 repo, draft)
- [Test ids change with the interface](atoms/testing/test-ids-change-with-the-interface.md): Test ids are a contract between the app and its browser tests: name them by feature, and change both sides in the same pull request. (rule, stack, web, 1 repo, draft)
- [Test path checks on a real folder](atoms/testing/test-path-checks-on-a-real-folder.md): Test a guard against path traversal in a real temporary folder with real `..` paths and a symlink that leads out, not with a mocked file system. (rule, universal, 1 repo, draft)
- [Test setup never writes environment files](atoms/testing/test-setup-never-writes-env-files.md): Pass test settings to the server process as environment variables; never copy a test env file over the one development uses. (rule, universal, 1 repo, draft)
- [Test SQL against a real database](atoms/testing/test-sql-against-a-real-database.md): Prove queries and transactions in a small suite that runs on a real test database; a test that mocks the database cannot find a wrong WHERE clause. (rule, universal, 1 repo, draft)
- [Tests call code the way production does](atoms/testing/tests-call-code-the-way-production-does.md): Give a function under test the same arguments and context its real callers pass; look the callers up first instead of using empty or default values. (rule, universal, 1 repo, draft)
- [Tests and checks on shared data clean up after themselves](atoms/testing/tests-on-shared-data-clean-up-after-themselves.md): A test that creates rows in a shared database deletes them in an after-all hook and restores changed rows in an after-each hook; manual batches keep a ledger. (rule, universal, 2 repos, draft)
- [Three tiers of checks, each at its own moment](atoms/testing/three-tiers-of-checks.md): Run targeted tests while working, the quick suite before handing files over, and the full suite at a merge; say what ran, what stood and why. (rule, universal, 4 repos, draft)
- [Try the production build before deploying](atoms/testing/try-the-production-build-before-deploying.md): Before a deploy, build for production, serve that output locally and walk the main paths; the development server does not show build problems. (rule, stack, web, 1 repo, draft)
- [Unit tests run with the network off](atoms/testing/unit-tests-run-with-the-network-off.md): CI runs the unit suite in a container with no network, so a test that quietly needs a service or the internet fails; tests that need one run in one job. (guard, universal, 1 repo, draft)
- [Update every test of changed behavior](atoms/testing/update-every-test-of-changed-behavior.md): When behavior changes, search the whole test tree for the old message, flag or value, update every match, and search again to confirm that none is left. (rule, universal, 1 repo, draft)
- [Wait on state, and freeze the clock](atoms/testing/wait-on-state-and-freeze-the-clock.md): Tests wait for the state they need, never a fixed sleep, and freeze the clock for any assertion that crosses a date boundary such as today or this week. (rule, universal, 6 repos, draft)

## tooling

- [A monitoring hook never blocks the session](atoms/tooling/a-monitoring-hook-never-blocks-the-session.md): A session hook that only checks or reports always exits with success and changes nothing, so its own failure costs a warning, not the session. (guard, stack, claude-code, 1 repo, draft)
- [A package ships the files its scripts load](atoms/tooling/a-package-ships-the-files-its-scripts-load.md): When you add or move a script in a package, add every file it loads, and run it from the unpacked package before release. (rule, universal, 1 repo, draft)
- [Ask in chat when the question tool is missing](atoms/tooling/ask-in-chat-when-the-question-tool-is-missing.md): If the structured question tool is not in this agent's tools, ask in chat with numbered options; never use a browser tool to ask, or retry in a loop. (rule, universal, 1 repo, draft)
- [Batch commands never wait for a person](atoms/tooling/batch-commands-never-wait-for-a-person.md): A command that works through many items, or runs in CI, asks nothing by default; questions and live views are options that must be turned on. (rule, universal, 1 repo, draft)
- [Build outputs go in one folder](atoms/tooling/build-outputs-go-in-one-folder.md): When the project compiles to a program, write it only to the output folder, with an explicit output option, never to the repo root. (rule, universal, 1 repo, draft)
- [Derive the allowlist from the artifact it governs](atoms/tooling/derive-the-allowlist-from-the-artifact.md): Generate a lint allowlist from what ships (the CSS classes that exist) instead of a hand list; test the extractor both ways, as over-collecting is silent. (guard, universal, 1 repo, draft)
- [Detach multi-hour jobs from the agent shell](atoms/tooling/detach-multi-hour-jobs-from-the-agent-shell.md): Start a job that runs for hours in a session of its own (setsid) with a log the user can tail; never as the agent shell's background child. (rule, universal, 1 repo, draft)
- [Drive an interactive terminal program through a pseudo-terminal](atoms/tooling/drive-a-terminal-program-through-a-pty.md): To test a full-screen terminal program without a terminal, run it in a pty, answer its queries, send one key per write, and read a rendered screen. (procedure, stack, terminal, 1 repo, draft)
- [Encode a house convention as a lint rule](atoms/tooling/encode-a-house-convention-as-a-lint-rule.md): A convention checkable from the syntax tree becomes a small custom lint rule whose message names the right way; the docs say which ones are enforced. (rule, universal, 4 repos, draft)
- [Format only the paths you edited](atoms/tooling/format-only-the-paths-you-edited.md): Run the formatter on the files you changed, never the whole repo unless asked; a whole-tree format rewrites unrelated files and buries the change. (rule, universal, 2 repos, draft)
- [A gate on history starts at a watermark](atoms/tooling/forward-only-gate-from-a-watermark.md): A check on immutable files (migrations) scans only those at or after a recorded version, so old files never need rewriting; the line is never lowered. (guard, universal, 1 repo, draft)
- [Gate on an allowlist of expected findings](atoms/tooling/gate-on-an-allowlist-of-expected-findings.md): When a scanner reports many findings that are by design, a script allows those declared shapes and fails on anything else; nobody reads the wall. (guard, universal, 1 repo, draft)
- [A health check after each deploy](atoms/tooling/health-check-after-a-deploy.md): The deploy job ends by fetching the live site: status 200, the app's root element in the page, and the deployed script free of the missing-settings error. (guard, stack, web, 1 repo, draft)
- [Ratchet a new convention with a per-file baseline](atoms/tooling/lint-ratchet-with-a-per-file-baseline.md): A lint rule allows each file its recorded count of an old pattern and fails on any more; new files get zero, and the baseline only goes down. (guard, universal, 1 repo, draft)
- [A program left running comes from a build folder of its own](atoms/tooling/long-running-builds-get-their-own-build-folder.md): A session that leaves a build of the project running in the background builds it into a separate folder, never the shared debug or release folder. (rule, stack, windows, 1 repo, draft)
- [Never leave the shell parked in another directory](atoms/tooling/never-leave-the-shell-in-another-directory.md): Work in other trees with git -C, absolute paths or a subshell; a stray cd retargets every later relative command, the user's own included. (rule, universal, 1 repo, draft)
- [Text with backslashes does not go through the shell](atoms/tooling/no-backslash-text-through-the-shell.md): Write text that contains a backslash with the file tools or a script file, never in a heredoc, an inline script, sed or printf in the shell tool. (rule, stack, claude-code+bash, 1 repo, draft)
- [No pipe on the left of && when the right side changes something](atoms/tooling/no-pipe-before-and-and-when-the-next-step-mutates.md): In `a | tail && b`, && sees tail's exit status, so b runs even when a failed; never chain a mutating step after a pipeline that way. (rule, universal, 2 repos, draft)
- [One definition of what gets checked](atoms/tooling/one-definition-of-what-gets-checked.md): The linter config, the commit hook, CI and the local check command read one shared definition of which files and steps are checked, instead of copies. (rule, universal, 2 repos, draft)
- [One isolated browser per agent session](atoms/tooling/one-isolated-browser-per-agent-session.md): Launch the browser-automation server with an isolated profile per session, close the browser when done, and never touch another session's browser. (rule, stack, playwright-mcp, 1 repo, draft)
- [One manifest for packing and installing](atoms/tooling/one-manifest-for-packing-and-installing.md): When a product has its own installer, list its files in one manifest that the package build, installer, uninstaller and tests all read. (rule, universal, 1 repo, draft)
- [One runtime version everywhere](atoms/tooling/one-runtime-version-everywhere.md): Use the one supported version of the language runtime, and change every place that selects it together - version files, images, CI and type definitions. (rule, universal, 3 repos, draft)
- [One script sets the version everywhere](atoms/tooling/one-script-sets-the-version-everywhere.md): When the version stands in more than one file, a script updates them all from one argument and then checks that they agree; nobody edits one by hand. (rule, universal, 1 repo, draft)
- [Open pull requests through the gate script](atoms/tooling/open-pull-requests-through-the-gate-script.md): Open pull requests with the project's wrapper, which runs the local integration gate first; never the bare create command. (rule, universal, 1 repo, draft)
- [Pick the running instance that belongs to this checkout](atoms/tooling/pick-the-instance-that-belongs-to-this-checkout.md): A script that reuses a running container or server picks the one bound to this checkout, and stops with a message when there are several or only others. (rule, universal, 1 repo, draft)
- [Changes to a public interface show up in review](atoms/tooling/public-interface-changes-show-up-in-review.md): A generated file lists the public interface and is committed; CI fails when the code no longer matches, so each change is accepted on purpose. (guard, stack, typescript, 1 repo, draft)
- [Put the content to decide on inside the question dialog](atoms/tooling/put-content-inside-the-question-dialog.md): When asking for a decision with the question tool, show the content, such as before and after, inside the dialog, never only in chat text before it. (rule, universal, 1 repo, draft)
- [Raise the version with every plugin change](atoms/tooling/raise-the-version-with-every-plugin-change.md): Any change to a plugin's commands, hooks or skills raises its version in the same change, because the host caches plugins by version. (rule, stack, agent-plugins, 1 repo, draft)
- [Read CI failures from the summary first](atoms/tooling/read-ci-failures-from-the-summary-first.md): To find why a pull request fails, list its checks, read the posted failure summary, then the report files, and read raw logs only for what is left. (procedure, stack, github, 1 repo, draft)
- [Refuse shell commands that pass backslash text to a writer](atoms/tooling/refuse-backslash-text-in-shell-commands.md): A pre-tool hook on Bash that refuses a backslash in a heredoc body or in a command that runs an inline script or writes with sed or awk. (guard, stack, claude-code+bash, 1 repo, draft)
- [Release packages are built by CI, not committed](atoms/tooling/release-packages-are-built-by-ci-not-committed.md): Do not keep built archives in the repo; CI builds them from the tagged commit and attaches them to the release, and one script builds the same locally. (rule, universal, 1 repo, draft)
- [Run commands inside the existing dev container](atoms/tooling/run-commands-in-the-existing-dev-container.md): Run the project's commands with exec in the dev container that is already running; never start a throwaway container, not even as a fallback. (rule, stack, docker, 1 repo, draft)
- [Run the installed tool, not a bare npx](atoms/tooling/run-the-installed-tool-not-a-bare-npx.md): Run a project's tools through its scripts; a bare `npx tsc` fetches a package from the registry when the local one is missing, and it may be another one. (rule, stack, npm, 1 repo, draft)
- [Scan tracked files for stray control bytes](atoms/tooling/scan-for-stray-control-bytes.md): A script that flags bytes 0x00 to 0x1F other than tab, LF and the CR of CRLF in tracked text files, skipping byte-exact fixtures. (guard, universal, 1 repo, draft)
- [A scheduled audit of the dependencies](atoms/tooling/scheduled-dependency-audit.md): CI checks shipped dependencies for known vulnerabilities on every pull request and on a weekly schedule, so new advisories surface without a code change. (guard, universal, 2 repos, draft)
- [Scratch files go only under the scratch folder](atoms/tooling/scratch-files-only-under-the-scratch-folder.md): A pre-tool hook that refuses a file written into the build folder unless it is under the scratch folder or another allowed folder. (guard, stack, claude-code, 1 repo, draft)
- [Search the deferred tools before calling a tool missing](atoms/tooling/search-deferred-tools-before-calling-one-missing.md): A tool absent from the visible list may be deferred; search the tool catalog for it before reporting that it is unavailable. (rule, stack, claude-code, 1 repo, draft)
- [Shape commands to match the approved permission rule](atoms/tooling/shape-commands-to-match-the-allow-list.md): When a permission rule approves commands by prefix, write commands so they match it, putting options after the approved prefix rather than before it. (rule, stack, claude-code, 1 repo, draft)
- [Each build carries its commit and build time](atoms/tooling/stamp-each-build.md): Have the build write its version, commit, dirty flag and build time into the output, and show them in the program and its log. (rule, universal, 1 repo, draft)
- [Start a new check report-only and earn strict mode](atoms/tooling/start-a-new-check-report-only.md): A new check that may raise false alarms ships reporting without failing, with a --strict flag; make it fail builds after watching its false-positive rate. (rule, universal, 1 repo, draft)
- [A stop hook checks that the app still loads](atoms/tooling/stop-hook-checks-the-running-app.md): When the agent finishes, a hook loads the running dev app; if the page is blank, it sends the agent one follow-up saying what failed and what to do. (guard, stack, cursor+web, 1 repo, draft)
- [Keep command output where the user can see it](atoms/tooling/tee-dont-hide-command-output.md): Let command output stream in a terminal the user can open; capture with tee, never a log only the agent reads; chat gets the conclusion, not the log. (rule, universal, 4 repos, draft)
- [Throwaway screenshots go in an ignored folder](atoms/tooling/throwaway-screenshots-go-in-an-ignored-folder.md): Save spot-check screenshots under one gitignored folder; never in the repo root or among the visual-test baselines. (rule, universal, 1 repo, draft)
- [Update through the tool's own mechanism](atoms/tooling/update-through-the-tools-own-mechanism.md): Upgrade a framework or generator with the update command it provides, not by copying files or editing versions by hand; go by hand only when it has none. (rule, universal, 1 repo, draft)
- [Use the project's package manager, and only that one](atoms/tooling/use-the-projects-package-manager.md): Install, add and run packages with the package manager the project's lockfile belongs to; never another one for the same ecosystem. (rule, universal, 3 repos, draft)
- [Verify that the built bundle holds its settings](atoms/tooling/verify-the-bundle-holds-its-settings.md): After a frontend build, search the output: the text of the missing-settings error must be absent, and the expected backend host must be present. (guard, stack, web, 1 repo, draft)
- [A versioned pre-commit hook, installed by the setup script](atoms/tooling/versioned-pre-commit-hook-installed-by-setup.md): Keep the pre-commit hook in the repo, have it lint only staged files by type, and have the setup scripts install it so every checkout runs it. (guard, universal, 2 repos, draft)

## typescript

- [Check what an index returns](atoms/typescript/check-what-an-index-returns.md): Turn on noUncheckedIndexedAccess, treat every array or map lookup as possibly missing, and do not weaken the shared config to silence an error. (rule, stack, typescript, 1 repo, draft)
- [const by default, strict equality always](atoms/typescript/const-and-strict-equality.md): Declare with `const`, with `let` only for a value that is reassigned, never `var`; compare with `===`, except `== null`; let the linter enforce both. (rule, stack, typescript+javascript, 1 repo, draft)
- [Use `@ts-expect-error`, never `@ts-ignore`](atoms/typescript/expect-type-errors-do-not-ignore-them.md): Where a type error must be suppressed, use `@ts-expect-error` with a reason; it fails when the error is gone, so the workaround is removed. (rule, stack, typescript, 1 repo, draft)
- [Named exports, not default ones](atoms/typescript/named-exports-not-default.md): Export by name, and import only from a module's public entry file, never from a file inside it. (rule, stack, typescript+javascript, 1 repo, draft)
- [No `any` in new TypeScript](atoms/typescript/no-any-in-typescript.md): Do not write `any`, or disable the lint rule against it; use `unknown` with a type guard, a generic or a real interface. (rule, stack, typescript, 4 repos, draft)
- [No non-null assertions](atoms/typescript/no-non-null-assertions.md): Do not write `value!` to silence the compiler; rearrange the check so the type narrows, or use a type guard, and turn the lint rule on. (rule, stack, typescript, 1 repo, draft)
- [No suppression of type errors at all](atoms/typescript/no-type-error-suppression-at-all.md): Use neither `@ts-ignore`, `@ts-expect-error` nor `@ts-nocheck`; a type error usually points at a larger problem, and that is what to fix. (rule, stack, typescript, 1 repo, draft)
- [One tag field tells the variants apart](atoms/typescript/one-tag-field-tells-variants-apart.md): Model a value that takes several forms as a union with one shared literal field, and switch on it, instead of one type full of optional fields. (rule, stack, typescript, 1 repo, draft)
- [Parse numbers from users strictly](atoms/typescript/parse-numbers-strictly.md): Reject input that is not entirely a number; `parseInt` turns "250abc" into 250, so a typo is saved as a value nobody entered. (rule, stack, javascript+typescript, 2 repos, draft)

## web

- [A reload works on every client-side route](atoms/web/a-reload-works-on-every-client-side-route.md): The host answers unknown page paths of a single-page app with the app's HTML and status 200; missing scripts and API paths still answer 404. (rule, stack, web, 1 repo, draft)
- [A route guard waits for the sign-in check](atoms/web/a-route-guard-waits-for-the-sign-in-check.md): A protected page has three states: checking, signed in, signed out; show a loading state while checking, and redirect only once the answer is known. (rule, stack, web, 2 repos, draft)
- [A skip link comes first](atoms/web/a-skip-link-comes-first.md): Make the first focusable element a link to the main content, hidden until it has the focus, on every page with a repeated header or menu. (rule, stack, web, 1 repo, draft)
- [Actions shown on hover stay visible on touch](atoms/web/actions-shown-on-hover-stay-visible-on-touch.md): A control that appears only on hover is always visible on devices without hover, and appears on keyboard focus too. (rule, stack, web, 1 repo, draft)
- [Buttons state their type](atoms/web/buttons-state-their-type.md): Write `type="button"` on every button that does not submit a form; without a type, a button inside a form submits it. (rule, stack, web, 1 repo, draft)
- [Cache hashed files for good, and the page never](atoms/web/cache-hashed-files-for-good-and-the-page-never.md): Files whose names contain a content hash get a one-year immutable cache header; the HTML that names them is revalidated on every request. (rule, stack, web, 1 repo, draft)
- [Cancel the request that was overtaken](atoms/web/cancel-the-request-that-was-overtaken.md): When a new search or filter starts, or the view closes, abort the earlier request, and never show an answer that belongs to older input. (rule, stack, web, 1 repo, draft)
- [Check a link's protocol before rendering it](atoms/web/check-a-links-protocol-before-rendering-it.md): Pass any URL from the database or a user through a helper that allows only http and https before it becomes an `href`; otherwise render no link. (rule, stack, web, 2 repos, draft)
- [Check a response before parsing it as JSON](atoms/web/check-a-response-before-parsing-it-as-json.md): Look at the status and content type before calling `json()`; error responses from middleware are often plain text or an HTML login page. (rule, stack, web, 1 repo, draft)
- [Check that UI is visible, not only present](atoms/web/check-rendered-visibility-not-presence.md): After changing overlays or styles, confirm in a real browser that the element is visible (computed display, opacity, size), not just in the DOM. (rule, stack, web, 1 repo, draft)
- [Clear stored auth state on sign-out and failed refresh](atoms/web/clear-stored-auth-on-sign-out.md): If the app keeps its own copy of the session, remove it on sign-out, in a `finally`, and whenever a refresh returns no session. (rule, stack, web, 3 repos, draft)
- [Critique the design of a visible change](atoms/web/critique-the-design-of-a-visible-change.md): After a visible change, run a design critique on its screenshot and report what was fixed and what was left, before calling the work done. (rule, universal, 1 repo, draft)
- [Use the design's variables and utilities, not literal values](atoms/web/design-tokens-not-literals.md): No color literals in views, scripts or new CSS; use the project's CSS variables and spacing utilities, and ask before adding a new color. (rule, stack, web, 4 repos, draft)
- [Dialogs hold the focus and give it back](atoms/web/dialogs-hold-the-focus-and-give-it-back.md): A modal dialog moves focus into itself, keeps Tab inside, closes on Escape, and returns focus to the control that opened it. (rule, stack, web, 2 repos, draft)
- [End-to-end tests assert real visibility](atoms/web/e2e-asserts-real-visibility.md): Browser tests for overlays assert real visibility with visibility matchers and computed styles, so present-but-invisible UI fails the suite. (guard, stack, web+playwright, 1 repo, draft)
- [Errors are tied to their field](atoms/web/errors-are-tied-to-their-field.md): Connect a field's error message with `aria-describedby`, set `aria-invalid` on the field, and announce an error that appears after an action. (rule, stack, web, 1 repo, draft)
- [An extension's service worker keeps no state in memory](atoms/web/extension-workers-keep-no-state-in-memory.md): The browser can stop an extension's background worker at any time; keep what must last in extension storage and read it back on each event. (rule, stack, browser-extension, 1 repo, draft)
- [Extensions ask for the fewest permissions](atoms/web/extensions-ask-for-the-fewest-permissions.md): Request only what the core feature needs: named hosts rather than all sites, `activeTab` for the current tab, optional permissions for extras. (rule, stack, browser-extension, 1 repo, draft)
- [Fix horizontal overflow at the flex item, not on the body](atoms/web/fix-overflow-at-the-flex-item.md): When a page scrolls sideways, give the flex or grid children that must shrink `min-width: 0`, or let them wrap; do not hide the overflow on `body`. (rule, stack, web, 2 repos, draft)
- [A generic sign-in error only for wrong credentials](atoms/web/generic-message-only-for-wrong-credentials.md): Answer a wrong user name or password with one generic message, but report network failures, rate limits and outages as what they are. (rule, stack, web, 2 repos, draft)
- [Give stored state a version](atoms/web/give-stored-state-a-version.md): State kept in browser storage carries a version number, holds only the fields worth restoring, and is migrated or dropped when its shape changes. (rule, stack, web, 1 repo, draft)
- [Headings do not skip levels](atoms/web/headings-do-not-skip-levels.md): Give each view one main heading and nest the rest without gaps; choose the level by structure, and set the size with a style. (rule, stack, web, 1 repo, draft)
- [Element ids are unique for each instance](atoms/web/ids-are-unique-per-instance.md): A component that needs an `id` generates one for each instance, so two copies on a page never share it. (rule, stack, web+react, 1 repo, draft)
- [Images get a reserved slot](atoms/web/images-get-a-reserved-slot.md): Give every image that loads later a container with a fixed aspect ratio, or width and height attributes, so that the page does not jump. (rule, stack, web, 1 repo, draft)
- [A list keeps its state when the user comes back from a detail page](atoms/web/list-state-survives-the-detail-page.md): Carry the list's filters, sort and page in the link to a detail page, so Back restores them; accept only a return address inside the app. (rule, stack, web, 1 repo, draft)
- [Native elements before ARIA](atoms/web/native-elements-before-aria.md): Use the HTML element that has the behavior built in (`button`, `a href`, `nav`, `main`, `label`) before adding a role to a `div`. (rule, stack, web, 2 repos, draft)
- [Never build a sentence from translated pieces](atoms/web/never-build-a-sentence-from-pieces.md): Translate a whole sentence as one message with named placeholders and plural forms; never join fragments or add an "s" in code. (rule, stack, web+i18n, 1 repo, draft)
- [Never put untrusted text into HTML](atoms/web/never-put-untrusted-text-into-html.md): Show text you did not write with `textContent` or the framework's normal output, never `innerHTML` or `dangerouslySetInnerHTML`; never use `eval`. (rule, stack, web+browser-extension, 3 repos, draft)
- [Never restore permissions from storage](atoms/web/never-restore-permissions-from-storage.md): Leave signed-in, admin and loading flags out of the state saved in the browser; they start as "no" and are set after the session check. (rule, stack, web, 1 repo, draft)
- [New UI meets WCAG AA and works by keyboard](atoms/web/new-ui-meets-wcag-aa.md): Every new piece of interface meets WCAG AA contrast, can be operated by keyboard alone, and gives icon-only controls an accessible label. (rule, stack, web, 6 repos, draft)
- [No @apply in Tailwind](atoms/web/no-apply-in-tailwind.md): Reuse a component, not a class made with `@apply`; keep the utilities in the markup, and use `@apply` only to restyle a third-party library. (rule, stack, tailwind, 1 repo, draft)
- [No folder that starts with an underscore in an extension](atoms/web/no-underscore-folders-in-an-extension.md): Chrome refuses to load an extension that holds a file or folder whose name starts with `_`, such as `__tests__`; only `_locales` is allowed. (rule, stack, browser-extension, 1 repo, draft)
- [One place reports an error](atoms/web/one-place-reports-an-error.md): If the shared request wrapper already shows an error to the user, a caller adds no message of its own, except in place of the wrapper's. (rule, stack, web, 1 repo, draft)
- [Only the data layer calls the backend](atoms/web/only-the-data-layer-calls-the-backend.md): Components and UI stores never call the data client; reads and writes go through the hooks in one folder, which handle errors, invalidation and types. (rule, stack, web, 3 repos, draft)
- [Optimistic updates roll back on failure](atoms/web/optimistic-updates-roll-back.md): Update the interface before the server answers only where a rollback is harmless; keep a snapshot, restore it on error, and refetch when settled. (rule, stack, web, 2 repos, draft)
- [Outside links and images do not leak the page](atoms/web/outside-links-and-images-do-not-leak-the-page.md): Give links users add `rel="noopener noreferrer"`, and load images from other sites with `referrerPolicy="no-referrer"`. (rule, stack, web, 1 repo, draft)
- [Panes respond to their own width](atoms/web/panes-respond-to-their-own-width.md): Content in a pane the user can resize, or that is reused in places of different width, reflows by container query, not by the width of the window. (rule, stack, web, 1 repo, draft)
- [Plugins use the host's style variables](atoms/web/plugins-use-the-hosts-style-variables.md): In a plugin, take colors and spacing from the host's CSS variables and put styles in classes with your own prefix, not inline. (rule, stack, css+plugins, 1 repo, draft)
- [A query key holds every input that changes the result](atoms/web/query-keys-hold-every-input.md): Put every input a query depends on into its cache key, build keys with a shared factory, and after a mutation invalidate every query it can change. (rule, stack, tanstack-query, 2 repos, draft)
- [Refetch when a live event arrives](atoms/web/refetch-when-a-live-event-arrives.md): Treat a realtime event as a sign that something changed and refetch the query; the payload is one bare row without its joined data. (rule, stack, web, 1 repo, draft)
- [Generated URLs keep working when the app lives under a subpath](atoms/web/relative-urls-for-subpath-mounting.md): When the app may be mounted under a path prefix, never generate a URL that leaves the prefix out; use the framework's prefix-aware helpers. (rule, stack, web, 1 repo, draft)
- [Respect the reduced-motion setting](atoms/web/respect-reduced-motion.md): When the user's system asks for reduced motion, remove or shorten animations and transitions through a `prefers-reduced-motion` media query. (rule, stack, web, 2 repos, draft)
- [Send the basic security headers](atoms/web/send-the-basic-security-headers.md): Every response of a site requires HTTPS and states that types are not guessed, who may frame it, what the referrer reveals, and where scripts may come from. (rule, stack, web, 1 repo, draft)
- [Render static markup on the server](atoms/web/server-render-static-markup.md): In a server-rendered app, JavaScript owns behavior, state and truly dynamic repeated content; page and dialog markup is rendered by the server. (rule, stack, server-rendered-web, 1 repo, draft)
- [Status is never shown by color alone](atoms/web/status-is-never-shown-by-color-alone.md): Every status, error or change of state also has a text label or an icon with a name, so it reads without color. (rule, stack, web, 2 repos, draft)
- [Status messages are announced](atoms/web/status-messages-are-announced.md): Put loading, saved and result-count messages in a `role="status"` region and urgent errors in `role="alert"`, so that a screen reader says them. (rule, stack, web, 2 repos, draft)
- [Store formatted text as its source, not as HTML](atoms/web/store-formatted-text-as-source-not-html.md): When users can format text, save it as Markdown, never HTML; have the server reject what is outside the allowed subset, and render it without raw HTML. (rule, stack, web, 1 repo, draft)
- [The page title names the view](atoms/web/the-page-title-names-the-view.md): Each route sets the document title to its own name followed by the product's, matching the visible heading. (rule, stack, web, 1 repo, draft)
- [The server enforces what the interface hides](atoms/web/the-server-enforces-what-the-interface-hides.md): Hiding or disabling a control by permission is only a convenience; the same permission is checked on the server for every action it protects. (rule, stack, web, 1 repo, draft)
- [Tracking waits for consent and stops when it is withdrawn](atoms/web/tracking-waits-for-consent-and-stops-with-it.md): Start analytics, marketing or error reporting only after consent, and switch the running client off when the user withdraws it. (rule, stack, web, 2 repos, draft)
- [UI mockups are dated HTML files opened for the user](atoms/web/ui-mockups-as-dated-html-files.md): Make UI mockups as date-prefixed HTML files, open them in the user's browser, screenshot the full page, critique and fix before presenting. (procedure, universal, 1 repo, draft)
- [Undefined CSS variables fail the check](atoms/web/undefined-css-variables-fail-the-check.md): A script fails when code writes var(--name) for a custom property no stylesheet defines; the browser drops such a declaration without any error. (guard, stack, web, 1 repo, draft)
- [Write Tailwind class names in full](atoms/web/write-tailwind-class-names-in-full.md): Never assemble a class name from parts, such as `text-${size}`; choose between complete names, because the build keeps only names it finds in the source. (rule, stack, tailwind, 2 repos, draft)

## workflow

- [A concern the user ruled out stays out](atoms/workflow/a-ruled-out-concern-stays-out.md): Once the user has said a consideration does not apply to some kind of work, never count it as a cost or a reason there again. (rule, universal, 1 repo, draft)
- [Ask before renames, moves and broad rewrites](atoms/workflow/ask-before-structural-churn.md): Before a rename, file move or broad rewrite nobody asked for, propose it with its reason and a smaller alternative; a general "refactor" does not authorize it. (rule, universal, 1 repo, draft)
- [Ask when a request leaves a product choice open](atoms/workflow/ask-when-a-request-leaves-a-product-choice-open.md): When a request is silent on a choice where either guess means rework (editable or display-only), ask before building; do not re-ask once stated. (rule, universal, 2 repos, draft)
- [Check the existing tools before proposing a new check](atoms/workflow/check-the-existing-tool-before-building-a-new-check.md): Before proposing a gate, script or check, read what the neighboring gate actually runs and confirm the tool does not already do it. (rule, universal, 1 repo, draft)
- [Check which build is running before diagnosing](atoms/workflow/check-which-build-is-running-before-diagnosing.md): When the user reports how the installed program behaves, first find out which build they are running, before looking for a cause in the source. (rule, universal, 2 repos, draft)
- [Count effort in the agent's time, not a person's](atoms/workflow/count-effort-in-agent-time.md): When weighing whether something is worth doing, estimate how long the agent takes, and name the cost that actually remains. (rule, universal, 1 repo, draft)
- [A design document only for a change that needs a design](atoms/workflow/design-docs-only-for-open-questions.md): Write a proposal and design for a change with an open question, wide reach or a new mechanism; build a small settled change directly, with its usual records. (rule, universal, 2 repos, draft)
- [Do not change the dev tooling to fit the agent's mistakes](atoms/workflow/dont-change-dev-tooling-to-fit-agent-mistakes.md): When the agent misuses a developer script or the container config, it fixes how it calls them; it does not edit the scripts or config to make its call work. (rule, universal, 1 repo, draft)
- [Do not unify parts of a product that differ on purpose](atoms/workflow/dont-unify-deliberate-differences.md): Where two surfaces deliberately behave differently, do not merge them or make one match the other without a product decision; verify each on its own. (rule, universal, 1 repo, draft)
- [The review comes before the final long run](atoms/workflow/external-review-before-the-final-long-run.md): Wait for the pull request's review and commit its fixes before starting the long pre-merge run, so that the run tests the final code once. (rule, universal, 1 repo, draft)
- [File the issue yourself, after searching for duplicates](atoms/workflow/file-the-issue-yourself-after-a-duplicate-search.md): Asked to file text as an issue, search open and closed issues, settle the repo, then create it with the command-line tool and report the link. (procedure, stack, github, 1 repo, draft)
- [Files may change while you work](atoms/workflow/files-may-change-while-you-work.md): The user or another session may edit files during your work; keep going, reread before you edit, and mention it only when it affects what you are doing. (rule, universal, 1 repo, draft)
- [Finish the requested batch, not a convenient slice of it](atoms/workflow/finish-the-batch-not-a-slice.md): When asked for the next step of a plan, do the whole next batch with its acceptance checks; do not hand back after one helper or test. (rule, universal, 1 repo, draft)
- [Fix a regression forward; ask before a broad rollback](atoms/workflow/fix-forward-ask-before-rollback.md): When an authorized change causes a regression, fix it while keeping the new implementation; ask before reverting large parts of the change. (rule, universal, 1 repo, draft)
- [A run does not stop the work beside it](atoms/workflow/keep-working-while-a-run-goes.md): While a run goes on, keep working on what does not depend on it; wait only for what reads its result and for the files it still reads or writes. (rule, universal, 1 repo, draft)
- [Leave the dev server running](atoms/workflow/leave-the-dev-server-running.md): Check whether the dev server is up and reuse it; start it without asking when needed; never stop it unless the user asks, and restart it only when idle. (rule, universal, 2 repos, draft)
- [List what a change touches before making it](atoms/workflow/list-what-a-change-touches-first.md): Before a source change, go through the known places where changes here cause side effects, check each, and name what was checked and what was not. (rule, universal, 1 repo, draft)
- [Mark code you are debugging](atoms/workflow/mark-code-you-are-debugging.md): While debugging a function that other sessions could also edit, put a comment with your session name above it, and remove it when you are done. (rule, universal, 1 repo, draft)
- [No subagents unless the user allows it for that task](atoms/workflow/no-subagents-without-permission.md): Do the work inline and in order; spawn a subagent only when the user has allowed it for that task, and tell it not to spawn its own. (rule, personal, 3 repos, draft)
- [No defensive changes nobody asked for](atoms/workflow/no-unrequested-hardening.md): Do not pin values, add gates or harden things outside the request; that is scope you invented. Propose it instead, with what it would prevent. (rule, universal, 2 repos, draft)
- [Paperwork goes at the merge, not at each change](atoms/workflow/paperwork-at-merge-cadence.md): Reviews, status rewrites and questions about kept behaviors are done once per merge; open questions wait on a silent list. (rule, universal, 1 repo, draft)
- [Preserve behavior unless the user authorizes a change](atoms/workflow/preserve-behavior-unless-authorized.md): A refactor, migration or cleanup keeps what users see and what is stored exactly as it was; improvements and old bug fixes need the user's specific yes. (rule, universal, 2 repos, draft)
- [A proposal states its non-goals](atoms/workflow/proposals-state-their-non-goals.md): Every proposal has a section on what the change does not do, and a later review finding about something listed there is dropped. (rule, universal, 1 repo, draft)
- [Removing a user-facing control needs a yes and a callout](atoms/workflow/removing-a-user-facing-control-needs-a-yes.md): Ask before removing any button, column, route, setting or keyboard path, unless asked this turn; list removals in a visible block, never buried. (rule, universal, 1 repo, draft)
- [Review the upstream project's new commits at each release](atoms/workflow/review-upstream-commits-at-each-release.md): At each merge into the main branch, read every upstream commit since the last review and give each one a recorded result. (rule, universal, 1 repo, draft)
- [Say when code is hard to work with](atoms/workflow/say-when-code-is-hard-to-work-with.md): When a piece of code is hard to understand or to change, tell the user where and why, instead of silently working around it. (rule, universal, 1 repo, draft)
- [Settle the version before the merge starts](atoms/workflow/settle-the-version-before-the-merge.md): At the start of a merge into the main branch, ask which version it brings, then set that version everywhere at once. (rule, universal, 1 repo, draft)
- [Start each session from the status file](atoms/workflow/start-each-session-from-the-status-file.md): Keep one status file with the current phase and next steps, and read it at the start of every session. (rule, universal, 1 repo, draft)
- [Suggest a version bump, but do not make one unasked](atoms/workflow/suggest-a-version-bump-but-ask.md): When a change seems to need a new version, say so and suggest patch, minor or major; change the version only after the user says yes. (rule, universal, 3 repos, draft)
- [A timed default instead of a question that blocks](atoms/workflow/timed-default-instead-of-a-blocking-question.md): For a routine choice with a safe default, ask in a plain message, name the default and a 60-second wait, then proceed. (rule, universal, 1 repo, draft)
- [Track significant work in an issue](atoms/workflow/track-significant-work-in-an-issue.md): Before a significant change, look for its issue or ask whether to create one; when done, record what was and was not done, then close it. (rule, personal, 1 repo, draft)
- [After two rounds of fixes, stop patching](atoms/workflow/two-fix-rounds-then-rethink.md): Allow at most two review-and-fix rounds per change; if a third still finds real bugs, stop and propose simplifying, cutting scope or reverting. (rule, universal, 2 repos, draft)
- [Undo a fix that did not help](atoms/workflow/undo-a-fix-that-did-not-help.md): When a change does not fix the problem, take it out before trying the next one, and reread the diff at the end for leftovers of failed attempts. (rule, universal, 2 repos, draft)
- [When the request changes, change the plan first](atoms/workflow/update-the-plan-when-the-request-changes.md): If what the user wants changes while a planned change is being built, stop and update the plan; do not bend the old design toward the new request. (rule, universal, 1 repo, draft)
- [Use OpenSpec for work that needs a design](atoms/workflow/use-openspec-for-significant-work.md): Plan work that needs a design as an OpenSpec change; if the CLI or openspec/ folder is missing, ask before installing it, then follow what init generates. (rule, personal, 4 repos, draft)
- [Use the project's own tools while working on it](atoms/workflow/use-the-projects-own-tools-on-it.md): When the project ships a formatter, linter, debugger or similar tool, use that tool in the work on the project, and report where it falls short. (rule, universal, 1 repo, draft)
- [Weigh build, refuse, wait and reuse as equal options](atoms/workflow/weigh-build-refuse-wait-and-reuse-equally.md): When asked whether to add a capability, treat building, refusing, waiting and composing existing features as equal options; pick one and say why. (rule, universal, 1 repo, draft)

## writing

- [Use only ASCII characters](atoms/writing/ascii-only.md): Write prose, chat and source files in ASCII characters only, except where the content itself needs others, such as names and quoted text. (rule, personal, 1 repo, draft)
- [A commit message says what changed and why](atoms/writing/commit-messages-say-what-and-why.md): A subject of up to 72 characters that completes "If applied, this commit will ...", and a wrapped body that names the specific behaviors, files or fixes. (rule, universal, 2 repos, draft)
- [No profanity](atoms/writing/no-profanity.md): The agent uses no profanity anywhere, and removes it from the repo's own text when found, while copied text keeps its words. (rule, personal, 1 repo, draft)
- [One spelling variety in new text](atoms/writing/one-spelling-variety-in-new-text.md): New prose, comments, identifiers and file names use one spelling variety; existing text is not swept, and copied text keeps its own. (rule, personal, 3 repos, draft)
- [Short separator rows in Markdown tables](atoms/writing/short-separator-rows-in-markdown-tables.md): Write three dashes per column in a Markdown table's separator row, plus any alignment colons; do not pad cells or dashes to line the columns up. (rule, personal, 1 repo, draft)
- [Keep diffs small; do not churn](atoms/writing/smallest-diff-no-churn.md): Fix what is wrong or missing and leave correct text and surrounding code as they are, even where they could be better worded. (rule, universal, 4 repos, draft)
- [Take today's date from the system](atoms/writing/use-todays-date-from-the-system.md): Use today's date, with its four-digit year, from the environment or the system clock for dates, examples and search ranges; never assume a year. (rule, universal, 8 repos, draft)
- [Write plainly and specifically](atoms/writing/write-plainly-and-specifically.md): Short sentences with one idea each, the point first and references after it, and the specifics kept: names, counts, exact messages. (rule, universal, 1 repo, draft)

## By stack

The atoms that need a certain language, OS, tool or kind of project, by each value of
`applies_to`. An atom that names several is listed under each.

### agent-plugins

- [Raise the version with every plugin change](atoms/tooling/raise-the-version-with-every-plugin-change.md) (tooling)

### bash

- [A script is functions and one call to main](atoms/bash/a-script-is-functions-and-one-call-to-main.md) (bash)
- [Declare an associative array before anything uses it](atoms/bash/declare-associative-arrays-before-use.md) (bash)
- [Declare a local variable apart from the command that fills it](atoms/bash/declare-local-apart-from-the-command.md) (bash)
- [An exit trap finishes its clean-up and keeps the exit code](atoms/bash/exit-traps-finish-and-keep-the-exit-code.md) (bash)
- [Find a file's own folder from BASH_SOURCE](atoms/bash/find-the-script-folder-from-bash-source.md) (bash)
- [Give commands that can hang a timeout](atoms/bash/give-commands-that-can-hang-a-timeout.md) (bash)
- [Know where set -e does not stop](atoms/bash/know-where-set-e-does-not-stop.md) (bash)
- [ShellCheck and shfmt settle Bash style](atoms/bash/lint-with-shellcheck-and-format-with-shfmt.md) (bash)
- [Match literal text as literal text](atoms/bash/match-literal-text-as-literal-text.md) (bash)
- [Prompts and messages go to standard error](atoms/bash/messages-for-people-go-to-stderr.md) (bash)
- [Never use printed file names as a list](atoms/bash/never-parse-ls-or-find-output.md) (bash)
- [No bare tests or increments under set -e](atoms/bash/no-bare-tests-or-increments-under-set-e.md) (bash)
- [Prefix the names in a function that returns by variable name](atoms/bash/prefix-the-names-in-functions-that-return-by-name.md) (bash)
- [Quote every expansion and build lists in arrays](atoms/bash/quote-expansions-and-build-lists-in-arrays.md) (bash)
- [Quote the heredoc delimiter unless you want expansion](atoms/bash/quote-the-heredoc-delimiter.md) (bash)
- [Read every line, in a loop that runs in this shell](atoms/bash/read-every-line-and-keep-the-loop-in-this-shell.md) (bash)
- [Run a critical command first, then filter its output](atoms/bash/run-a-critical-command-before-filtering-its-output.md) (bash)
- [Scheduled scripts do not rely on the login PATH](atoms/bash/scheduled-scripts-do-not-rely-on-path.md) (bash)
- [Strict mode in scripts, explicit checks in libraries](atoms/bash/strict-mode-in-scripts-explicit-checks-in-libraries.md) (bash)
- [Temporary files come from mktemp](atoms/bash/temporary-files-come-from-mktemp.md) (bash)
- [Check that a value is a number before doing arithmetic with it](atoms/bash/validate-a-number-before-arithmetic.md) (bash)
- [Text with backslashes does not go through the shell](atoms/tooling/no-backslash-text-through-the-shell.md) (tooling)
- [Refuse shell commands that pass backslash text to a writer](atoms/tooling/refuse-backslash-text-in-shell-commands.md) (tooling)

### browser-extension

- [Mock the host API in one setup file](atoms/testing/mock-the-host-api-in-one-setup-file.md) (testing)
- [An extension's service worker keeps no state in memory](atoms/web/extension-workers-keep-no-state-in-memory.md) (web)
- [Extensions ask for the fewest permissions](atoms/web/extensions-ask-for-the-fewest-permissions.md) (web)
- [Never put untrusted text into HTML](atoms/web/never-put-untrusted-text-into-html.md) (web)
- [No folder that starts with an underscore in an extension](atoms/web/no-underscore-folders-in-an-extension.md) (web)

### claude-code

- [Ask the user before a command that touches the index](atoms/git/ask-before-index-commands.md) (git)
- [Refuse a plain move or delete of a tracked file](atoms/git/refuse-plain-move-or-delete-of-tracked-files.md) (git)
- [Load key definitions at the start of a session](atoms/meta/load-key-definitions-at-session-start.md) (meta)
- [Refuse writes into a read-only folder](atoms/safety/refuse-writes-to-read-only-paths.md) (safety)
- [A monitoring hook never blocks the session](atoms/tooling/a-monitoring-hook-never-blocks-the-session.md) (tooling)
- [Text with backslashes does not go through the shell](atoms/tooling/no-backslash-text-through-the-shell.md) (tooling)
- [Refuse shell commands that pass backslash text to a writer](atoms/tooling/refuse-backslash-text-in-shell-commands.md) (tooling)
- [Scratch files go only under the scratch folder](atoms/tooling/scratch-files-only-under-the-scratch-folder.md) (tooling)
- [Search the deferred tools before calling a tool missing](atoms/tooling/search-deferred-tools-before-calling-one-missing.md) (tooling)
- [Shape commands to match the approved permission rule](atoms/tooling/shape-commands-to-match-the-allow-list.md) (tooling)

### cron

- [Scheduled scripts do not rely on the login PATH](atoms/bash/scheduled-scripts-do-not-rely-on-path.md) (bash)

### css

- [Plugins use the host's style variables](atoms/web/plugins-use-the-hosts-style-variables.md) (web)

### cursor

- [A stop hook checks that the app still loads](atoms/tooling/stop-hook-checks-the-running-app.md) (tooling)

### docker

- [Run commands inside the existing dev container](atoms/tooling/run-commands-in-the-existing-dev-container.md) (tooling)

### github

- [Read CI failures from the summary first](atoms/tooling/read-ci-failures-from-the-summary-first.md) (tooling)
- [File the issue yourself, after searching for duplicates](atoms/workflow/file-the-issue-yourself-after-a-duplicate-search.md) (workflow)

### github-actions

- [The deploy job builds only the commit CI passed](atoms/safety/deploy-only-the-commit-ci-passed.md) (safety)

### i18n

- [Never build a sentence from translated pieces](atoms/web/never-build-a-sentence-from-pieces.md) (web)

### javascript

- [No test-only hooks in production code](atoms/code/no-test-hooks-in-production-code.md) (code)
- [Run fake timers to the end and assert the outcome](atoms/testing/assert-outcomes-not-timer-steps.md) (testing)
- [Assert async errors so that the test cannot pass silently](atoms/testing/assert-rejections-so-they-cannot-pass-silently.md) (testing)
- [const by default, strict equality always](atoms/typescript/const-and-strict-equality.md) (typescript)
- [Named exports, not default ones](atoms/typescript/named-exports-not-default.md) (typescript)
- [Parse numbers from users strictly](atoms/typescript/parse-numbers-strictly.md) (typescript)

### jest

- [Mock only the part you replace](atoms/testing/mock-only-the-part-you-replace.md) (testing)

### nodejs

- [Child-process handlers act once and clean up](atoms/code/child-process-handlers-settle-once.md) (code)
- [Clean up before process.exit](atoms/code/clean-up-before-process-exit.md) (code)

### npm

- [Run the installed tool, not a bare npx](atoms/tooling/run-the-installed-tool-not-a-bare-npx.md) (tooling)

### openspec

- [The planning tool's config carries the rules for its artifacts](atoms/meta/planning-tool-config-carries-artifact-rules.md) (meta)

### playwright

- [End-to-end tests assert real visibility](atoms/web/e2e-asserts-real-visibility.md) (web)

### playwright-mcp

- [One isolated browser per agent session](atoms/tooling/one-isolated-browser-per-agent-session.md) (tooling)

### plugins

- [Mock the host API in one setup file](atoms/testing/mock-the-host-api-in-one-setup-file.md) (testing)
- [Plugins use the host's style variables](atoms/web/plugins-use-the-hosts-style-variables.md) (web)

### postgres

- [An update policy needs a select policy](atoms/postgres/an-update-policy-needs-a-select-policy.md) (postgres)
- [Audit columns are stamped by the database](atoms/postgres/audit-columns-are-stamped-by-the-database.md) (postgres)
- [Check every query when a policy changes](atoms/postgres/check-every-query-when-a-policy-changes.md) (postgres)
- [Compare the whole contract when a function replaces a query](atoms/postgres/compare-the-contract-when-a-function-replaces-a-query.md) (postgres)
- [Grant access in the migration itself](atoms/postgres/grant-access-in-the-migration-itself.md) (postgres)
- [Limit which columns a role may change](atoms/postgres/limit-which-columns-a-role-may-change.md) (postgres)
- [Merge duplicates before a stricter unique index](atoms/postgres/merge-duplicates-before-a-stricter-unique-index.md) (postgres)
- [One lock target per migration file](atoms/postgres/one-lock-target-per-migration-file.md) (postgres)
- [Repeat a partial index's condition in the query](atoms/postgres/repeat-a-partial-indexs-condition-in-the-query.md) (postgres)
- [Roles that act can write the audit log](atoms/postgres/roles-that-act-can-write-the-audit-log.md) (postgres)
- [Set function options in the definition, never by ALTER](atoms/postgres/set-function-options-in-the-definition.md) (postgres)
- [Write row-level security policies that stay fast](atoms/supabase/fast-row-level-security-policies.md) (supabase)
- [Never authorize from data the user can edit](atoms/supabase/never-authorize-from-data-the-user-can-edit.md) (supabase)

### python

- [No test-only hooks in production code](atoms/code/no-test-hooks-in-production-code.md) (code)
- [Every Python definition gets a docstring](atoms/python/docstrings-on-everything.md) (python)
- [The linter enforces docstrings](atoms/python/lint-enforces-docstrings.md) (python)
- [Run Python in the project's environment](atoms/python/run-python-in-the-projects-environment.md) (python)

### rails

- [Partials declare their locals](atoms/rails/partials-declare-their-locals.md) (rails)
- [Permitted parameters belong to controllers](atoms/rails/permitted-params-live-in-controllers.md) (rails)
- [Let the database do the querying](atoms/rails/query-through-active-record.md) (rails)
- [Rules about what a record may hold are model validations](atoms/rails/record-rules-are-model-validations.md) (rails)

### react

- [Callbacks stay out of effect dependencies](atoms/react/callbacks-stay-out-of-effect-dependencies.md) (react)
- [Error boundaries at the page, the section and the list item](atoms/react/error-boundaries-at-page-section-and-item.md) (react)
- [Memoize only after measuring](atoms/react/memoize-only-after-measuring.md) (react)
- [Rapid handlers read the latest state](atoms/react/rapid-handlers-read-the-latest-state.md) (react)
- [Server data stays out of the UI store](atoms/react/server-state-stays-out-of-the-ui-store.md) (react)
- [Subscribe to the part of the store you show](atoms/react/subscribe-to-the-part-of-the-store-you-show.md) (react)
- [An automated accessibility check in component and page tests](atoms/testing/axe-check-in-component-and-page-tests.md) (testing)
- [No snapshots of whole components](atoms/testing/no-snapshots-of-components.md) (testing)
- [Element ids are unique for each instance](atoms/web/ids-are-unique-per-instance.md) (web)

### ruby

- [No test-only hooks in production code](atoms/code/no-test-hooks-in-production-code.md) (code)

### server-rendered-web

- [Render static markup on the server](atoms/web/server-render-static-markup.md) (web)

### supabase

- [An update policy needs a select policy](atoms/postgres/an-update-policy-needs-a-select-policy.md) (postgres)
- [Check every query when a policy changes](atoms/postgres/check-every-query-when-a-policy-changes.md) (postgres)
- [Roles that act can write the audit log](atoms/postgres/roles-that-act-can-write-the-audit-log.md) (postgres)
- [A write confirms the row it changed](atoms/supabase/a-write-confirms-the-row-it-changed.md) (supabase)
- [Ask the server who the user is before sensitive work](atoms/supabase/ask-the-server-who-the-user-is-before-sensitive-work.md) (supabase)
- [Give each subscription its own name and watch its status](atoms/supabase/each-subscription-has-a-name-and-a-watched-status.md) (supabase)
- [Write row-level security policies that stay fast](atoms/supabase/fast-row-level-security-policies.md) (supabase)
- [Never authorize from data the user can edit](atoms/supabase/never-authorize-from-data-the-user-can-edit.md) (supabase)
- [Escape and quote user input in PostgREST filters](atoms/supabase/quote-values-in-postgrest-filters.md) (supabase)
- [Row-level security on every exposed table](atoms/supabase/row-level-security-on-every-exposed-table.md) (supabase)
- [The service key never reaches a client](atoms/supabase/the-service-key-never-reaches-a-client.md) (supabase)

### systemd

- [Scheduled scripts do not rely on the login PATH](atoms/bash/scheduled-scripts-do-not-rely-on-path.md) (bash)

### tailwind

- [No @apply in Tailwind](atoms/web/no-apply-in-tailwind.md) (web)
- [Write Tailwind class names in full](atoms/web/write-tailwind-class-names-in-full.md) (web)

### tanstack-query

- [A fresh query client for each test](atoms/testing/fresh-query-client-per-test.md) (testing)
- [A query key holds every input that changes the result](atoms/web/query-keys-hold-every-input.md) (web)

### terminal

- [Drive an interactive terminal program through a pseudo-terminal](atoms/tooling/drive-a-terminal-program-through-a-pty.md) (tooling)

### typescript

- [No test-only hooks in production code](atoms/code/no-test-hooks-in-production-code.md) (code)
- [Run fake timers to the end and assert the outcome](atoms/testing/assert-outcomes-not-timer-steps.md) (testing)
- [Assert async errors so that the test cannot pass silently](atoms/testing/assert-rejections-so-they-cannot-pass-silently.md) (testing)
- [No .ts and .tsx test files of the same name side by side](atoms/testing/no-ts-and-tsx-tests-of-the-same-name.md) (testing)
- [Changes to a public interface show up in review](atoms/tooling/public-interface-changes-show-up-in-review.md) (tooling)
- [Check what an index returns](atoms/typescript/check-what-an-index-returns.md) (typescript)
- [const by default, strict equality always](atoms/typescript/const-and-strict-equality.md) (typescript)
- [Use `@ts-expect-error`, never `@ts-ignore`](atoms/typescript/expect-type-errors-do-not-ignore-them.md) (typescript)
- [Named exports, not default ones](atoms/typescript/named-exports-not-default.md) (typescript)
- [No `any` in new TypeScript](atoms/typescript/no-any-in-typescript.md) (typescript)
- [No non-null assertions](atoms/typescript/no-non-null-assertions.md) (typescript)
- [No suppression of type errors at all](atoms/typescript/no-type-error-suppression-at-all.md) (typescript)
- [One tag field tells the variants apart](atoms/typescript/one-tag-field-tells-variants-apart.md) (typescript)
- [Parse numbers from users strictly](atoms/typescript/parse-numbers-strictly.md) (typescript)

### vitest

- [Mock only the part you replace](atoms/testing/mock-only-the-part-you-replace.md) (testing)

### vue

- [No snapshots of whole components](atoms/testing/no-snapshots-of-components.md) (testing)

### web

- [Ask the server who the user is before sensitive work](atoms/supabase/ask-the-server-who-the-user-is-before-sensitive-work.md) (supabase)
- [Compare a branch with its base on screen](atoms/testing/compare-a-branch-with-its-base-on-screen.md) (testing)
- [Find elements the way a user does](atoms/testing/find-elements-the-way-a-user-does.md) (testing)
- [Offer the user a signed-in view of the change](atoms/testing/offer-a-signed-in-view-of-the-change.md) (testing)
- [Prepare browser tests through the API](atoms/testing/prepare-browser-tests-through-the-api.md) (testing)
- [Prove a user-visible change with screenshots](atoms/testing/prove-ui-changes-with-screenshots.md) (testing)
- [Sample browser checks per batch; sweep only before claiming full coverage](atoms/testing/sample-browser-checks-per-batch.md) (testing)
- [Smoke-test the running app after a dependency bump](atoms/testing/smoke-test-the-app-after-a-dependency-bump.md) (testing)
- [Test at the layer that can see the behavior](atoms/testing/test-at-the-layer-that-can-see-the-behavior.md) (testing)
- [Test ids change with the interface](atoms/testing/test-ids-change-with-the-interface.md) (testing)
- [Try the production build before deploying](atoms/testing/try-the-production-build-before-deploying.md) (testing)
- [A health check after each deploy](atoms/tooling/health-check-after-a-deploy.md) (tooling)
- [A stop hook checks that the app still loads](atoms/tooling/stop-hook-checks-the-running-app.md) (tooling)
- [Verify that the built bundle holds its settings](atoms/tooling/verify-the-bundle-holds-its-settings.md) (tooling)
- [A reload works on every client-side route](atoms/web/a-reload-works-on-every-client-side-route.md) (web)
- [A route guard waits for the sign-in check](atoms/web/a-route-guard-waits-for-the-sign-in-check.md) (web)
- [A skip link comes first](atoms/web/a-skip-link-comes-first.md) (web)
- [Actions shown on hover stay visible on touch](atoms/web/actions-shown-on-hover-stay-visible-on-touch.md) (web)
- [Buttons state their type](atoms/web/buttons-state-their-type.md) (web)
- [Cache hashed files for good, and the page never](atoms/web/cache-hashed-files-for-good-and-the-page-never.md) (web)
- [Cancel the request that was overtaken](atoms/web/cancel-the-request-that-was-overtaken.md) (web)
- [Check a link's protocol before rendering it](atoms/web/check-a-links-protocol-before-rendering-it.md) (web)
- [Check a response before parsing it as JSON](atoms/web/check-a-response-before-parsing-it-as-json.md) (web)
- [Check that UI is visible, not only present](atoms/web/check-rendered-visibility-not-presence.md) (web)
- [Clear stored auth state on sign-out and failed refresh](atoms/web/clear-stored-auth-on-sign-out.md) (web)
- [Use the design's variables and utilities, not literal values](atoms/web/design-tokens-not-literals.md) (web)
- [Dialogs hold the focus and give it back](atoms/web/dialogs-hold-the-focus-and-give-it-back.md) (web)
- [End-to-end tests assert real visibility](atoms/web/e2e-asserts-real-visibility.md) (web)
- [Errors are tied to their field](atoms/web/errors-are-tied-to-their-field.md) (web)
- [Fix horizontal overflow at the flex item, not on the body](atoms/web/fix-overflow-at-the-flex-item.md) (web)
- [A generic sign-in error only for wrong credentials](atoms/web/generic-message-only-for-wrong-credentials.md) (web)
- [Give stored state a version](atoms/web/give-stored-state-a-version.md) (web)
- [Headings do not skip levels](atoms/web/headings-do-not-skip-levels.md) (web)
- [Element ids are unique for each instance](atoms/web/ids-are-unique-per-instance.md) (web)
- [Images get a reserved slot](atoms/web/images-get-a-reserved-slot.md) (web)
- [A list keeps its state when the user comes back from a detail page](atoms/web/list-state-survives-the-detail-page.md) (web)
- [Native elements before ARIA](atoms/web/native-elements-before-aria.md) (web)
- [Never build a sentence from translated pieces](atoms/web/never-build-a-sentence-from-pieces.md) (web)
- [Never put untrusted text into HTML](atoms/web/never-put-untrusted-text-into-html.md) (web)
- [Never restore permissions from storage](atoms/web/never-restore-permissions-from-storage.md) (web)
- [New UI meets WCAG AA and works by keyboard](atoms/web/new-ui-meets-wcag-aa.md) (web)
- [One place reports an error](atoms/web/one-place-reports-an-error.md) (web)
- [Only the data layer calls the backend](atoms/web/only-the-data-layer-calls-the-backend.md) (web)
- [Optimistic updates roll back on failure](atoms/web/optimistic-updates-roll-back.md) (web)
- [Outside links and images do not leak the page](atoms/web/outside-links-and-images-do-not-leak-the-page.md) (web)
- [Panes respond to their own width](atoms/web/panes-respond-to-their-own-width.md) (web)
- [Refetch when a live event arrives](atoms/web/refetch-when-a-live-event-arrives.md) (web)
- [Generated URLs keep working when the app lives under a subpath](atoms/web/relative-urls-for-subpath-mounting.md) (web)
- [Respect the reduced-motion setting](atoms/web/respect-reduced-motion.md) (web)
- [Send the basic security headers](atoms/web/send-the-basic-security-headers.md) (web)
- [Status is never shown by color alone](atoms/web/status-is-never-shown-by-color-alone.md) (web)
- [Status messages are announced](atoms/web/status-messages-are-announced.md) (web)
- [Store formatted text as its source, not as HTML](atoms/web/store-formatted-text-as-source-not-html.md) (web)
- [The page title names the view](atoms/web/the-page-title-names-the-view.md) (web)
- [The server enforces what the interface hides](atoms/web/the-server-enforces-what-the-interface-hides.md) (web)
- [Tracking waits for consent and stops when it is withdrawn](atoms/web/tracking-waits-for-consent-and-stops-with-it.md) (web)
- [Undefined CSS variables fail the check](atoms/web/undefined-css-variables-fail-the-check.md) (web)

### windows

- [A program left running comes from a build folder of its own](atoms/tooling/long-running-builds-get-their-own-build-folder.md) (tooling)

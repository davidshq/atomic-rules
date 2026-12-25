# Source report: Eccentric-Quality-Solutions/udm-vpn-monitor

- repo: https://github.com/Eccentric-Quality-Solutions/udm-vpn-monitor
- commit read: `1694599de9176606b4c80e0cbd7a84d3f66fca07` (2026-08-02)
- license: MIT. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- result: 20 atoms new or first attested here, 18 existing atoms gained a source, 6 passages skipped.
- second pass (2026-12-23, same commit), of the guides written for people: 33 atoms new or first attested here,
  2 existing atoms gained a source, 6 passages skipped.
- third pass (2026-12-23, same commit), of guides and decision records: 14 atoms new or first attested here,
  13 existing atoms gained a source, 11 rows skipped.
- command pass (2026-12-23, same commit), a second reading of the commands, skills and rules: 5 atoms new or
  first attested here, 0 existing atoms gained or kept a source, 2 rows skipped.

## Origin

The review commands address the agent directly in the owner's voice, so they are `origin: user`. The
rest is `unknown`.

## Files read

- CLAUDE.md
- .cursor/rules/*.mdc (10 files)
- .cursor/commands/*.md (9 files, without the generated OpenSpec ones)
- openspec/config.yaml
- docs/reference/CODE_REVIEW_LESSONS_LEARNED.md (lessons 4 to 8, 16, 20a, 28 and the summary of all
  of them)
- docs/testing/RELEVANT_TESTS.md (opening)
- scripts/shellcheck-safe.sh
- scripts/hooks/pre-commit (opening)
- docs/reference/BASH_CODING_GUIDE.md, CODE_PATTERNS.md, CODE_REVIEW_LESSONS_LEARNED.md (all lessons), ACCEPTABLE_RISKS.md: second pass
- docs/testing/BATS_GUIDE.md (tags and running tests): second pass
- DEVELOPER.md: third pass
- docs/adr/ (all 32 decision records): third pass
- docs/testing/TEST_PATTERNS.md, TEST_STRATEGY.md, TEST_MAINTENANCE.md, RELEVANT_TESTS.md: third pass
- docs/reference/VERSIONING.md, DRY_OPPORTUNITIES.md, DEV_TROUBLESHOOTING.md: third pass
- docs/ISSUES_AND_TECH_DECISIONS.md, CODE_WALKTHROUGH_CHECKLIST.md: third pass

## Files not read, and why

- OpenSpec skills and commands, where present: vendored (`author: openspec`, `generatedBy`), not
  read.
- The deployment and troubleshooting checklists in the root folder, the guides to single tools and scripts (`IPSEC_GUIDE.md`, `IP_XFRM_*.md`,
  `docs/scripts/`), `ARCHITECTURE.md`, `STATE_SYSTEM.md` and `MANAGEMENT_SERVER.md`: product and
  reference documents.
- A second, older checkout of the same repo was compared: its rules are an earlier version of these.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 28, Avoid Over-Engineering Edge Case Protections; .cursor/commands/code-review.md, "Are you overarchitecting"; "We want to write good code but also pragmatic code" | new | code/build-the-smallest-thing-that-meets-the-request | also from Eccentric-Quality-Solutions/interactive-review, davidshq/QB64Fresh, davidshq/chronicle |
| .cursor/rules/documenting-knowledge.mdc, last two bullets | new | code/doc-comments-say-what-the-name-does-not | also from davidshq/QB64Fresh |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 16, Don't Log Success When Operations Fail; lessons 14, 20a and 29 | new | code/no-success-message-after-a-failure | also from Eccentric-Quality-Solutions/interactive-review |
| .cursor/rules/no-new-dependencies.mdc, whole rule; openspec/config.yaml, rules.design, first and last items | new | code/only-tools-the-target-machine-has |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 3, Verify Function Signatures Match Calls | new | code/read-the-definition-before-using-it | also from davidshq/QB64Fresh |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 4, Remove Debug Code, Don't Just Comment It | new | code/remove-debug-code-do-not-comment-it-out |  |
| .cursor/rules/code-patterns.mdc, first bullet; CLAUDE.md, Atomic File Writes | new | code/write-state-files-atomically | also from davidshq/chronicle |
| .cursor/commands/code-review.md, "Are there any TODOs"; .cursor/rules/project-conventions.mdc, "add suggestions to FUTURE.md" | new | docs/keep-needed-work-apart-from-ideas | also from davidshq/forgetfulme |
| .cursor/commands/codebase-review.md, whole command | new | review/check-the-whole-codebase-and-its-direction | also from davidshq/QB64Fresh, davidshq/chronicle |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 5, Verify Findings Before Documenting | new | review/verify-a-finding-before-reporting-or-fixing-it | also from Eccentric-Quality-Solutions/interactive-review, davidshq/forgetfulme |
| .cursor/commands/analyze-vpn.md, whole command | new | safety/anonymize-a-log-before-reading-it |  |
| .cursor/rules/linting-formatting.mdc, "Never run shellcheck with -x"; scripts/shellcheck-safe.sh, header comment | new | safety/cap-the-memory-of-risky-runs | also from davidshq/QB64Fresh |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, item 47 | new | testing/a-test-that-cannot-load-its-code-fails |  |
| .cursor/rules/testing.mdc, "Use a timeout"; "Per-test duration limit" | new | testing/every-test-run-has-a-timeout |  |
| docs/testing/RELEVANT_TESTS.md, whole file; .cursor/rules/testing.mdc, "Run relevant tests for your changes"; openspec/config.yaml, rules.tasks, first item | new | testing/keep-a-code-to-test-table |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 7, Test Coverage Should Match Code Paths | new | testing/tests-call-code-the-way-production-does |  |
| .cursor/rules/update-related-tests.mdc, whole rule; .cursor/rules/testing.mdc, "When code behavior changes, update related tests" | new | testing/update-every-test-of-changed-behavior |  |
| .cursor/rules/debugging.mdc, whole rule; CLAUDE.md, Important Guidelines, item 7 | new | workflow/mark-code-you-are-debugging |  |
| .cursor/commands/prep-for-commit.md, second and third bullets | new | workflow/suggest-a-version-bump-but-ask | also from Eccentric-Quality-Solutions/interactive-review |
| .cursor/rules/project-conventions.mdc, "If a change does not fix the problem, revert it"; .cursor/commands/code-review.md, "In the process of debugging..." | new | workflow/undo-a-fix-that-did-not-help | also from davidshq/chronicle |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, item 43 | merged | code/delete-what-loses-its-last-caller |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 14, Track Error State When Functions Log But Don't Exit | merged | code/errors-keep-their-cause-and-are-never-swallowed |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 6, Check for Code Duplication Across Files | merged | code/reuse-the-helper-that-exists |  |
| .cursor/commands/prep-for-commit.md, first bullet | merged | docs/changelog-entry-ships-with-the-change |  |
| .cursor/commands/lessons-learned.md, whole command; docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, whole file | merged | docs/keep-a-lessons-file |  |
| openspec/config.yaml, context and rules | merged | meta/planning-tool-config-carries-artifact-rules |  |
| .cursor/rules/documenting-knowledge.mdc, second bullet | merged | meta/rules-live-in-the-repo-not-agent-memory |  |
| .cursor/commands/codebase-review.md, "general priority ... as well as the pragmatic priority" | merged | review/rate-each-item-for-priority |  |
| .cursor/commands/code-review.md, whole command | merged | review/review-the-sessions-own-changes |  |
| .cursor/commands/codebase-review.md, second bullet | merged | review/role-played-review-panel |  |
| .cursor/rules/project-conventions.mdc, "DO NOT FIT CODE TO TESTS"; .cursor/rules/update-related-tests.mdc, What to update, item 3 | merged | testing/do-not-weaken-the-product-to-pass-a-test |  |
| .cursor/rules/testing.mdc, "Run relevant tests for your changes" | merged | testing/three-tiers-of-checks |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, item 41 | merged | tooling/no-pipe-before-and-and-when-the-next-step-mutates |  |
| .cursor/rules/testing.mdc, first bullet; "Ensure tests stream output" | merged | tooling/tee-dont-hide-command-output |  |
| .cursor/rules/project-conventions.mdc, "When git commit hooks or associated scripts are updated" | merged | tooling/versioned-pre-commit-hook-installed-by-setup |  |
| .cursor/rules/project-conventions.mdc, "When multiple equally valid implementation paths exist" | merged | workflow/ask-when-a-request-leaves-a-product-choice-open |  |
| .cursor/rules/minimize-churn.mdc, whole rule; .cursor/rules/code-patterns.mdc, last bullet | merged | writing/smallest-diff-no-churn |  |
| .cursor/rules/documenting-knowledge.mdc, first bullet | merged | writing/use-todays-date-from-the-system |  |
| error-handling.mdc; CLAUDE.md error handling, logging, exit codes | skipped | | project helpers |
| project-conventions.mdc, one platform, no backwards compatibility | skipped | | project decision |
| testing.mdc, "a subset of tests" means test cases | skipped | | project wording |
| evaluate-code-patterns.md | skipped | | a review against this project's own pattern list |
| lessons 1, 2, 9 to 13, 15, 17 to 27 and summary items 30 to 53 not named above | skipped | | shell, awk, SSH and domain specifics; candidates for a `bash` domain |
| openspec/config.yaml, scenario format and platform context | skipped | | project instance of meta/planning-tool-config-carries-artifact-rules |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/reference/CODE_PATTERNS.md, Pattern: Entry Script Structure (`main()` and `BASH_SOURCE` Guard) | skipped |  | atom deleted in review by the owner, 2026-12-23 |
| docs/reference/BASH_CODING_GUIDE.md, Pre-Declaring Associative Arrays for Sourced Files; docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, item 33 | new | bash/declare-associative-arrays-before-use |  |
| docs/reference/BASH_CODING_GUIDE.md, Common Strict Mode Pitfalls, pitfall 2 | new | bash/declare-local-apart-from-the-command |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lessons 20, 21 and 21a; Summary, item 38; docs/reference/BASH_CODING_GUIDE.md, Cleanup Functions and EXIT Traps; EXIT Traps Must Disable `set -e` | new | bash/exit-traps-finish-and-keep-the-exit-code |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, items 34 and 42; docs/reference/BASH_CODING_GUIDE.md, Directory Setup | new | bash/find-the-script-folder-from-bash-source |  |
| docs/reference/BASH_CODING_GUIDE.md, Common Strict Mode Pitfalls; Capture Exit Codes to Survive `set -e` | new | bash/know-where-set-e-does-not-stop |  |
| docs/reference/BASH_CODING_GUIDE.md, ShellCheck; shfmt; Project enforcement | new | bash/lint-with-shellcheck-and-format-with-shfmt |  |
| docs/reference/CODE_PATTERNS.md, Pattern: Interactive User Input; Pattern: Command-Line Argument Parsing | skipped |  | atom deleted in review by the owner, 2026-12-23 |
| docs/reference/BASH_CODING_GUIDE.md, Do Not Parse `ls`, `find`, or Command Output as Filename Lists | new | bash/never-parse-ls-or-find-output |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, item 49; docs/reference/BASH_CODING_GUIDE.md, Post-Increment with `set -e` Pitfall; `set -e` + `[[ condition ]] && command` in sourced libraries | new | bash/no-bare-tests-or-increments-under-set-e |  |
| docs/reference/BASH_CODING_GUIDE.md, Passing Arrays by Reference (Namerefs); Returning Values via `printf -v` (Variable Name Parameters) | skipped |  | atom deleted in review by the owner, 2026-12-23 |
| docs/reference/BASH_CODING_GUIDE.md, Always Quote Variables; Regular Arrays; Common Array Mistakes; docs/reference/CODE_PATTERNS.md, Pattern: Always Quote Variable Expansions | new | bash/quote-expansions-and-build-lists-in-arrays |  |
| docs/reference/CODE_PATTERNS.md, Pattern: Quote Heredoc Delimiters Appropriately | skipped |  | atom deleted in review by the owner, 2026-12-23 |
| docs/reference/BASH_CODING_GUIDE.md, Reading Files Line by Line; Process Substitution; docs/reference/CODE_PATTERNS.md, Pattern: Read File Line by Line; Pattern: Process Substitution for Reading Function Output | new | bash/read-every-line-and-keep-the-loop-in-this-shell |  |
| docs/reference/CODE_PATTERNS.md, Pattern: Avoid Masking Command Failures in Pipelines; docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, item 41 | new | bash/run-a-critical-command-before-filtering-its-output |  |
| docs/reference/BASH_CODING_GUIDE.md, Platform-Specific Considerations; docs/reference/CODE_PATTERNS.md, Pattern: Check Command Availability Before Use | new | bash/scheduled-scripts-do-not-rely-on-path |  |
| docs/reference/BASH_CODING_GUIDE.md, Enable Strict Mode; Error Handling in Library Modules; docs/reference/CODE_PATTERNS.md, Pattern: Use Strict Mode in Main Scripts | new | bash/strict-mode-in-scripts-explicit-checks-in-libraries |  |
| docs/reference/BASH_CODING_GUIDE.md, Temporary File Creation; Security Checklist | new | bash/temporary-files-come-from-mktemp |  |
| docs/reference/BASH_CODING_GUIDE.md, Validate Numeric Input | new | bash/validate-a-number-before-arithmetic |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 29, Log Messages Must Accurately Reflect the Operation Performed | new | code/no-success-message-after-a-failure | folded in from a-log-line-says-what-was-done 2026-12-23 |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 25, Always Re-Check Critical State; lesson 15, Handle Race Conditions in Process Management Operations | new | code/check-the-real-state-before-a-critical-action |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, item 30; lesson 26, Handle Hash Collisions in Anonymization Functions | new | code/deduplicate-on-every-identifying-attribute |  |
| docs/reference/CODE_PATTERNS.md, Pattern: Wrap Network Commands with Timeout | new | code/every-network-call-has-a-timeout |  |
| docs/reference/CODE_PATTERNS.md, Pattern: Early Returns and Guard Clauses | new | code/handle-the-exceptions-first-and-return | also from opensearch-project/OpenSearch-Dashboards |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 10, Use Character-by-Character Parsing for Complex Syntax; Summary, item 48 | new | code/parse-quoted-text-with-a-parser |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, lesson 11, Always Persist Corrected Values After Validation | new | code/save-the-value-you-corrected |  |
| docs/reference/CODE_PATTERNS.md, Pattern: Defer State Writes When Same-Run Logic Depends on Previous Value | new | code/write-the-new-value-after-its-readers-are-done |  |
| docs/reference/CODE_PATTERNS.md, Pattern: Validate Paths Before Deletion Operations; Pattern: Protect Against Symlink Attacks in Deletion Operations | new | safety/check-the-path-before-a-recursive-delete |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, item 44 | new | testing/each-test-sets-up-its-own-state | folded in from restore-global-state-even-when-a-test-fails 2026-12-23 |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, item 53 | new | tooling/a-package-ships-the-files-its-scripts-load |  |
| docs/reference/CODE_REVIEW_LESSONS_LEARNED.md, Summary, item 50 | new | tooling/batch-commands-never-wait-for-a-person |  |
| .cursor/rules/testing.mdc, "Per-test duration limit"; docs/testing/BATS_GUIDE.md, Slow Test Tagging, Running Tests | new | testing/mark-slow-tests-and-leave-them-out-of-quick-runs | also from davidshq/dev-principles |
| docs/reference/ACCEPTABLE_RISKS.md, whole file | new | review/keep-a-list-of-accepted-risks |  |
| docs/reference/CODE_PATTERNS.md, Pattern: Atomic File Writes | merged | code/write-state-files-atomically |  |
| docs/reference/ACCEPTABLE_RISKS.md, opening | merged | review/check-the-whole-codebase-and-its-direction |  |
| BASH_CODING_GUIDE.md, naming, function comments, formatting | skipped | | house style; shfmt and ShellCheck cover the rest |
| BASH_CODING_GUIDE.md, performance, floating point, debugging with `set -x`, file locking | skipped | | reference material, not a rule |
| BASH_CODING_GUIDE.md, `sshpass` with `ssh -f`; awk has no ceiling function | skipped | | facts about one tool |
| BASH_CODING_GUIDE.md, "Numeric compare when value may be non-numeric" | skipped | | wrong: both forms evaluate the value as code; see the note in bash/validate-a-number-before-arithmetic |
| CODE_PATTERNS.md, state file names, fake mode, cron and keepalive control, platform limits | skipped | | facts about one codebase |
| CODE_REVIEW_LESSONS_LEARNED.md, lessons 12, 13, 17 to 19, 22 to 24, 27; items 31, 32, 35 to 37, 39, 51, 52 | skipped | | project helpers or details, or too small for an atom |

## Candidates, third pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/ISSUES_AND_TECH_DECISIONS.md, UDM Platform Constraints (What Doesn't Work or Isn't There) | new | bash/give-commands-that-can-hang-a-timeout |  |
| docs/adr/0011-security-measures-ip-validation-fixed-string-matching.md, Context; Decision | new | bash/match-literal-text-as-literal-text |  |
| docs/adr/0026-detection-reliability-safeguard.md, Decision; docs/adr/0025-network-partition-detection.md, Decision; docs/ISSUES_AND_TECH_DECISIONS.md, False positives — environment | new | code/a-check-that-could-not-run-is-not-a-failure |  |
| docs/adr/0020-sa-rekey-detection-and-handling.md, Decision | new | bash/a-counter-that-restarts-gets-a-new-baseline |  |
| docs/adr/0003-tiered-recovery-system.md, Decision; docs/ISSUES_AND_TECH_DECISIONS.md, Tiered recovery (log → surgical xfrm → full restart) | new | code/automatic-recovery-goes-from-narrow-to-wide |  |
| docs/adr/0008-rate-limiting-and-cooldown-periods.md, Decision; docs/ISSUES_AND_TECH_DECISIONS.md, Tiered recovery (log → surgical xfrm → full restart) | new | code/limit-how-often-recovery-acts |  |
| docs/adr/0031-system-wide-failure-detection-and-coordination.md, Decision | new | code/many-failures-at-once-have-one-cause |  |
| docs/adr/0028-state-passing-pattern-for-detection-functions.md, Decision | new | code/read-shared-state-once-per-run |  |
| docs/adr/0002-lockfile-protection-mechanism.md, Context; Decision; docs/ISSUES_AND_TECH_DECISIONS.md, State, locking, and persistence | new | code/scheduled-runs-hold-a-lock | also from davidshq/mac-store-crawler |
| docs/testing/TEST_PATTERNS.md, 6. Mock Setup and Cleanup; 19. Mock All Commands Used by Recovery Verification; 24. Mock Counter Design: Account for All Phases When Testing Specific Behavior; docs/testing/TEST_MAINTENANCE.md, Common Mock Pattern Issues | new | testing/a-fake-command-answers-every-call |  |
| docs/reference/VERSIONING.md, Version Number Locations; Automated Version Update | new | tooling/one-script-sets-the-version-everywhere |  |
| docs/reference/DRY_OPPORTUNITIES.md, 2. Install file manifest in two places; Highest-ROI Next Step | skipped |  | atom deleted in review by the owner, 2026-12-24 |
| DEVELOPER.md, Error Code Constants | new | code/exit-codes-say-what-failed |  |
| DEVELOPER.md, 8. Git Pre-commit Hook; docs/reference/VERSIONING.md, Best Practices | new | tooling/release-packages-are-built-by-ci-not-committed |  |
| docs/testing/TEST_PATTERNS.md, 22. Test Setup: Heredoc Variable Expansion | skipped |  | atom deleted in review by the owner, 2026-12-23 |
| docs/adr/0027-enhanced-command-availability-checking.md, Decision | merged | bash/scheduled-scripts-do-not-rely-on-path |  |
| docs/ISSUES_AND_TECH_DECISIONS.md, Recovery failures | merged | code/deduplicate-on-every-identifying-attribute |  |
| docs/adr/0010-configuration-schema-validation.md, Decision | merged | code/read-settings-through-one-module |  |
| docs/adr/0012-atomic-file-operations.md, Decision | merged | code/write-state-files-atomically |  |
| docs/ISSUES_AND_TECH_DECISIONS.md, Patterns We Keep Relearning | merged | code/write-the-new-value-after-its-readers-are-done |  |
| docs/adr/0022-phase-1-detection-deferred.md, Future Consideration | merged | docs/keep-a-monitor-for-worth-list |  |
| docs/testing/TEST_MAINTENANCE.md, Common Fixture Parameter Mistakes | merged | testing/a-test-that-cannot-load-its-code-fails |  |
| docs/testing/TEST_STRATEGY.md, Test Execution Best Practices | merged | testing/mark-slow-tests-and-leave-them-out-of-quick-runs |  |
| docs/testing/TEST_PATTERNS.md, 5. Test Setup and Teardown | merged | testing/each-test-sets-up-its-own-state | folded in from restore-global-state-even-when-a-test-fails 2026-12-23 |
| docs/reference/DRY_OPPORTUNITIES.md, Acceptable Duplication (Do Not Chase) | merged | docs/keep-a-not-doing-list |  |
| DEVELOPER.md, Error Handling | merged | bash/strict-mode-in-scripts-explicit-checks-in-libraries |  |
| DEVELOPER.md, 8. Git Pre-commit Hook | merged | tooling/versioned-pre-commit-hook-installed-by-setup |  |
| docs/adr, 0001, 0004, 0005, 0007, 0009, 0014 to 0017, 0019, 0023, 0024, 0029, 0032 | skipped |  | design of one product, or general practice without a rule |
| docs/adr, 0013 and 0030 | skipped |  | superseded: checksums on state files and central fallback functions were both removed |
| docs/adr, 0006, multi-method detection with fallback | skipped |  | an ordered fallback of one product; the part that travels is in code/a-check-that-could-not-run-is-not-a-failure |
| docs/adr, 0018, one logging module; 0021, choice of test framework | skipped |  | covered by the project-pattern atoms, or a choice of tool |
| TEST_PATTERNS.md, fake mode, fixtures, tags, location names, state helpers (sections 1 to 4, 8 to 13, 21, 23, 25 to 29) | skipped |  | helpers of one test suite |
| TEST_PATTERNS.md, 16 and 20, order of validation and valid test settings | skipped |  | too small for an atom, and tied to one start-up order |
| TEST_STRATEGY.md and TEST_MAINTENANCE.md, philosophy, pyramid, review checklists, weekly to quarterly tasks | skipped |  | general advice; no check an agent could break |
| VERSIONING.md, semantic versioning | skipped |  | a public standard, restated |
| ISSUES_AND_TECH_DECISIONS.md, platform limits and the timeline | skipped |  | facts about one device; the general part is in code/only-tools-the-target-machine-has |
| CODE_WALKTHROUGH_CHECKLIST.md; DEV_TROUBLESHOOTING.md | skipped |  | a tour of one codebase; two notes on one service |
| DEVELOPER.md, tools, naming, function documentation, workflow, project helpers | skipped |  | set-up and house style; the bash atoms cover the general part |

## Candidates, command pass

Where this table and an earlier one disagree about a passage, this one holds.

| source | disposition | atom | note |
|---|---|---|---|
| .cursor/commands/lessons-learned.md, whole command | new | docs/record-the-lessons-of-a-session | also from davidshq/mac |
| .cursor/commands/prep-for-commit.md, whole command | new | git/prepare-the-staged-changes-for-a-commit | also from davidshq/obsidian-plugins-advanced, o19s/hello-ltr |
| .cursor/commands/pragmatic-engineer.md, whole command; .cursor/commands/get-pragmatic.md, whole command; .cursor/commands/code-review.md, "Always give a pragmatic engineers opinion" | new | review/ask-whether-it-is-worth-doing |  |
| .cursor/commands/evaluate-code-patterns.md, whole command | new | review/audit-the-code-against-the-documented-patterns |  |
| .cursor/commands/review-tests.md, whole command | new | testing/review-the-tests-you-changed | also from davidshq/forgetfulme |
| code-review, codebase-review commands | skipped |  | covered by the review atoms, which already cite it |
| analyze-vpn command | skipped |  | covered by safety/anonymize-a-log-before-reading-it |

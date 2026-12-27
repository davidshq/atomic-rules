# Source report: davidshq/qb64rust

- repo: https://github.com/davidshq/qb64rust
- commit read: `4511b75e40a17590fa4f3a7e626b7093cbcd1509` (2026-12-21)
- license: MIT
- extracted: 2026-12-21
- result: 86 new atoms, 0 merged (the library was empty), 21 candidates skipped, 12 vendored files not mined
- second pass (same day, same commit): 11 atoms from files the first inventory missed (the planning
  tool's config, and code and config that cite `AGENTS.md`). The inventory script now finds both.

## Files read

| path | lines | note |
|---|---|---|
| CLAUDE.md | 4 | imports AGENTS.md |
| AGENTS.md | 192 | root rules |
| docs/rules/documents.md | 78 | imported |
| docs/rules/git.md | 41 | imported |
| docs/rules/openspec.md | 18 | imported |
| docs/rules/other-projects.md | 21 | imported |
| docs/rules/panel.md | 45 | imported |
| docs/rules/sources.md | 35 | imported |
| docs/rules/testing.md | 160 | imported |
| docs/rules/writing.md | 46 | imported |
| .claude/settings.json | 18 | one PreToolUse hook |
| tools/hooks/guard_tool.py | 202 | the hook |
| tools/hooks/common.py | 46 | the hook's helpers |
| tools/hooks/README.md | 28 | what the hook does and misses |
| .claude/skills/release/SKILL.md | 176 | the owner's skill |
| openspec/config.yaml | 57 | second pass: the owner's rules for planning artifacts |
| tools/repo_check/check_repo.py, test_check_repo.py | 180 | second pass: guard |
| .github/workflows/repo-check.yml | 20 | second pass: runs check_repo.py |
| tools/legacy_tests/mask.py | 42 | second pass: guard |
| tools/check/fetch_merge.py | 175 | second pass: docstring and apply_patch only |
| tools/legacy_tests/run_legacy_tests.py | 5046 | second pass: host_skip only |
| ruff.toml, .pylintrc.toml, deny.toml | 97 | second pass: lint and license guards |
| .github/workflows/macos-suites.yml | 260 | second pass: header comment only |
| other files citing AGENTS.md (check.py, steps.py, clean.py, tools/linux/*.sh, extract_qb64fresh_snippets.py, suites.ps1) | | second pass: the citing lines only. Each points back at a rule already extracted. |

## Files not read, and why

| path | why |
|---|---|
| .claude/skills/openspec-*/SKILL.md (6) | vendored: `author: openspec`, `generatedBy: "1.14.0"`. Headers read only. |
| .claude/commands/opsx/*.md (6) | near-duplicates of those six skills (0.76 to 1.0). Headers read only. |
| tools/hooks/test_hooks.py | tests of the hook; the hook and its README were read |
| docs/DECISIONS.md and the other 20 mentioned documents | project records, not rules. Not opened. |

## Candidates

The candidates are grouped under a heading for each file. In each table, **source** names the part of that file the row came from (a rule number, a heading, a quoted phrase), and **disposition**: `new` (a new atom was written), `merged` (the passage was added as a source to an existing atom), `split` (one passage became several atoms), `skipped` (no atom; the note says why).

### AGENTS.md

| source | disposition | atom | note |
|---|---|---|---|
| opening: "Never save anything to memory only" | new | meta/rules-live-in-the-repo-not-agent-memory | |
| opening: `@docs/rules/<name>.md` imports | new | meta/topic-files-imported-by-the-root | pattern |
| opening: a document named without a folder | skipped | | project shorthand for its own paths |
| "Start each session by reading STATUS.md" | new | workflow/start-each-session-from-the-status-file | |
| "Read DECISIONS.md before changing direction"; "Project decisions" | new | docs/keep-a-dated-decision-log | two passages, one atom |
| "Layout" | new | docs/keep-a-layout-map | |
| human rule 1 | split | git/user-owns-the-index, git/rename-tracked-files-with-git-mv, safety/a-yes-covers-one-action, safety/a-hook-refusal-is-not-an-error-to-work-around | |
| human rule 2 | new | safety/nothing-private-in-the-repo | |
| human rule 3 | new | git/no-agent-attribution | |
| working rule 1 | split | workflow/no-subagents-without-permission, safety/a-yes-covers-one-action | second source passage for the latter |
| working rule 2: this repo is the project; edit real files, not symlinks | skipped | | project layout |
| working rule 2: the reference clones | new | safety/reference-clones-are-read-only | parameterized |
| working rule 2: the fork | new | git/fork-work-on-a-branch-push-only-when-asked | with other-projects.md |
| working rule 2: the SDK's release changes only in a change of its own | skipped | | one line, no reason given; too thin to state generally |
| working rule 2: a port's records go in the port's repo | new | docs/records-live-in-the-repo-they-describe | principle lifted |
| working rule 5 | new | tooling/no-backslash-text-through-the-shell | |
| working rule 8: do not match machine-dependent results bit for bit | skipped | | project decision about one reference implementation. A principle for porting projects could be lifted later. |
| working rule 16 | new | docs/code-change-updates-its-docs-in-the-same-change | |
| working rule 20 | new | workflow/a-ruled-out-concern-stays-out | principle lifted |
| working rule 21 | new | python/docstrings-on-everything | |
| working rule 22: where runtime code goes | skipped | | project layout |
| working rule 23 | new | review/review-the-repo-in-session-not-the-open-file | |
| working rule 24: no talk of 1.0 | skipped | | project decision about its own versions |
| rules 3, 4, 6, 7, 9 to 15, 17 to 19 | | | pointers to the imported files below |

### CLAUDE.md

| source | disposition | atom | note |
|---|---|---|---|
| whole file | new | meta/one-rules-file-imported-per-tool | pattern |

### docs/rules/documents.md

| source | disposition | atom | note |
|---|---|---|---|
| archive read only when needed | new | docs/archive-is-read-only-when-needed | |
| archive: when a study is archived, numbering | skipped | | project procedure |
| what is completed moves to the archive | new | docs/completed-work-moves-to-the-archive | one-file archive kept as a variant |
| an answer moves only after the live text says it | new | docs/completed-work-moves-to-the-archive | folded in from live-text-says-the-answer-before-archiving 2026-12-22 |
| todo files hold what is still to do; a done item is removed | new | docs/completed-work-moves-to-the-archive | two bullets; first filed as an atom of its own, merged 2026-12-26 |
| a document describes things as they are now | new | docs/describe-the-present-not-the-history | |
| paperwork at the merge cadence | new | workflow/paperwork-at-merge-cadence | |
| QB64pe's new commits reviewed at each merge | new | workflow/review-upstream-commits-at-each-release | with release skill section 2 |

### docs/rules/git.md

| source | disposition | atom | note |
|---|---|---|---|
| rule 12 | new | git/new-branch-tracks-itself | source gives no reason; the atom's reason is inferred and says so |
| rule 13 | split | git/read-the-diff-before-describing-it, writing/commit-messages-say-what-and-why | the status check was first filed as an atom of its own, merged 2026-12-26 |
| rule 18 | new | git/hand-over-in-the-main-checkout | |

### docs/rules/openspec.md

| source | disposition | atom | note |
|---|---|---|---|
| rule 11 | new | workflow/design-docs-only-for-open-questions | OpenSpec's name removed |
| rule 11, OpenSpec as the tool | merged | workflow/use-openspec-for-significant-work | added 2026-12-21: the tool choice, kept out of the universal atom |

### docs/rules/other-projects.md

| source | disposition | atom | note |
|---|---|---|---|
| rule 3, the tiers | new | sourcing/classify-outside-code-by-what-may-be-taken | the tier scheme kept; the named projects are the parameter |
| rule 3, the fork tier | new | git/fork-work-on-a-branch-push-only-when-asked | second source passage |

### docs/rules/panel.md

| source | disposition | atom | note |
|---|---|---|---|
| "the panel" | new | review/role-played-review-panel | |
| the languages a feature is compared with | skipped | | the list is this project's. "Keep a standing comparison set" could be lifted later. |
| count effort in Claude's time | new | workflow/count-effort-in-agent-time | |
| a run's machine time is the user's time | new | testing/large-runs-once-at-the-end-of-a-change | folded in from machine-time-is-the-users-time 2026-12-22 |

### docs/rules/sources.md

| source | disposition | atom | note |
|---|---|---|---|
| rule 15 | split | sourcing/agent-text-is-not-a-user-ruling, sourcing/follow-the-rule-and-ask-when-it-is-in-the-way | |
| rule 17 | new | sourcing/check-outside-facts-in-their-source | |

### docs/rules/testing.md

| source | disposition | atom | note |
|---|---|---|---|
| rule 6, opening paragraph | split | testing/three-tiers-of-checks, testing/read-the-log-never-rerun-to-read | |
| opening: the pass cache and when an uncached run is due | skipped | | project test tooling |
| large runs go once, at the end | new | testing/large-runs-once-at-the-end-of-a-change | |
| no extra `just merge` or `just full` | split | testing/large-runs-once-at-the-end-of-a-change, testing/three-tiers-of-checks | first bullet (full run only at a merge) moved to three-tiers-of-checks 2026-12-21; folded in from no-redundant-large-runs 2026-12-22 |
| a failure that passes alone needs nothing | merged | testing/confirm-a-red-before-blaming-the-code | first an atom of its own, pass-on-rerun-is-reported-in-one-line; merged 2026-12-21 |
| a merge can run on GitHub's runners | skipped | | project tooling; the asking part is in the release skill |
| while a full run goes, host runs stay small | new | testing/no-heavy-work-beside-a-timed-run | |
| a run does not stop the work beside it | new | workflow/keep-working-while-a-run-goes | |
| measure unit-test coverage with the short step | skipped | | project tooling |
| large runs go in the suites VM | new | testing/heavy-runs-off-the-workstation | parameterized |
| a script beside a check, bounded retries | new | safety/helper-scripts-bounded-retries | origin: agent |
| never run a program that makes Windows ask; the hidden desktop does not hide SHELL | new | safety/no-runs-that-interrupt-the-user | two rules, one principle |
| a game port's own play script is not such a run | skipped | | exception for named scripts |
| a program left running comes from its own build folder | new | tooling/long-running-builds-get-their-own-build-folder | Windows |
| a program that turns an extension on is not a QB64pe program | skipped | | project test classification |
| downloads in a VM arrive corrupted | new | testing/environment-failure-is-not-a-product-failure | principle lifted |

### docs/rules/writing.md

| source | disposition | atom | note |
|---|---|---|---|
| rule 9 | new | writing/one-spelling-variety-in-new-text | parameterized |
| rule 10 | split | writing/write-plainly-and-specifically, writing/commit-messages-say-what-and-why | |
| rule 14 | new | writing/smallest-diff-no-churn | |
| rule 14 and rule 19, "this limits…", "this is an exception to…" | new | meta/state-how-rules-limit-each-other | pattern |
| rule 19 | new | writing/no-profanity | |

### tools/hooks/ and .claude/settings.json

| source | disposition | atom | note |
|---|---|---|---|
| guard: staging commands | new | git/ask-before-index-commands | guard |
| guard: move or delete of a tracked file | new | git/refuse-plain-move-or-delete-of-tracked-files | guard |
| guard: backslash text | new | tooling/refuse-backslash-text-in-shell-commands | guard |
| guard: writes under the build folder | new | tooling/scratch-files-only-under-the-scratch-folder | guard, parameterized |
| guard: writes under the reference clone | new | safety/refuse-writes-to-read-only-paths | guard |
| README: "exists because rule text was not followed" | new | meta/enforce-a-rule-that-text-did-not-hold | pattern |
| the refusal messages; refuse versus ask | new | meta/guard-messages-say-what-to-do-instead | pattern |
| README: tests, known limits, how to turn it off | new | meta/a-guard-has-tests-and-listed-limits | pattern |
| README: no hook refuses a test run or holds a session | skipped | | history of a removed gate |
| settings: `enableArtifact: false` | skipped | | a setting, no rule stated |
| the hook's code | | | described in the guard atoms, not copied. No `.files/` folders were made. |

### .claude/skills/release/SKILL.md

| source | disposition | atom | note |
|---|---|---|---|
| the skill as a whole, and AGENTS.md rule 7's pointer | new | meta/place-each-convention-by-when-it-must-fire | pattern; folded in from occasion-procedures-live-in-a-skill 2026-12-22 |
| section 1 | new | workflow/settle-the-version-before-the-merge | |
| section 2 | new | workflow/review-upstream-commits-at-each-release | second source passage |
| section 3 | skipped | | covered by workflow/paperwork-at-merge-cadence |
| section 4, items 1 and 2 | skipped | | project procedure |
| section 4, item 3 | new | workflow/external-review-before-the-final-long-run | |
| section 5, items 1 and 2 | new | safety/scan-release-artifacts-before-publishing | |
| section 5, item 3 | new | testing/clean-machine-check-when-packaging-changed | |
| section 6, where the merge runs | new | workflow/timed-default-instead-of-a-blocking-question | |
| section 6, a failure is run again alone | merged | testing/confirm-a-red-before-blaming-the-code | second source passage |
| section 6, the rest | skipped | | project procedure and tooling |
| section 6 end; section 7 item 1 | new | git/merge-and-tag-only-on-the-users-word | |
| section 7, items 2 to 4 | skipped | | project procedure |

### Second pass: openspec/config.yaml

| source | disposition | atom | note |
|---|---|---|---|
| rules.tasks, entry 1: do not restate the standing rules | new | meta/state-each-rule-once | folded in from plans-name-standing-rules-once 2026-12-22 |
| rules.tasks, entries 2 and 3; rules.design | new | docs/single-source-of-truth | pattern, several entries |
| rules.tasks, entry 2: counts written by a tool, never by hand | new | docs/never-hand-edit-generated-files | folded in from generated-numbers-never-by-hand 2026-12-22 |
| rules.tasks, entry 4: name the reference pages | merged | docs/code-change-updates-its-docs-in-the-same-change | same rule as working rule 16; no source entry added, same repo |
| the file as a whole | new | meta/planning-tool-config-carries-artifact-rules | pattern |

### Second pass: enforcement found by citation

| source | disposition | atom | note |
|---|---|---|---|
| tools/repo_check/check_repo.py, private paths | new | safety/scan-tracked-files-for-private-paths | guard; linked from safety/nothing-private-in-the-repo |
| tools/repo_check/check_repo.py, control bytes | new | tooling/scan-for-stray-control-bytes | guard; linked from tooling/no-backslash-text-through-the-shell |
| tools/legacy_tests/mask.py | new | safety/mask-local-paths-when-recording-output | guard |
| tools/check/fetch_merge.py; macos-suites.yml header | new | safety/scan-ci-output-before-it-enters-the-repo | guard |
| run_legacy_tests.py host_skip (network, clipboard) | new | testing/mark-and-skip-tests-that-disturb-the-user | guard; the clipboard case also added to safety/no-runs-that-interrupt-the-user |
| ruff.toml, .pylintrc.toml | merged | python/ruff | guard |
| deny.toml | new | sourcing/dependency-license-policy-in-ci | guard |
| tools/linux/build_qb64pe.sh: reference clone cloned with --no-checkout | skipped | | a technique for one script, covered by safety/reference-clones-are-read-only |
| tools/winvm/suites.ps1: refuses without the SDK folder | skipped | | project tooling |

### Across files

| source | disposition | atom | note |
|---|---|---|---|
| "(user, date)" on nearly every rule | new | meta/every-rule-records-who-and-when | pattern |
| the "*Why:*" paragraphs | new | meta/a-rule-carries-its-incident | pattern |

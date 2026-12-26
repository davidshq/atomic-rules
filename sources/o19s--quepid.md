# Source report: o19s/quepid

- repo: https://github.com/o19s/quepid
- commit read: `180f2b209fe14c1880424d7bc643a12886148f3c` (2026-12-17)
- license: Apache-2.0. Practices are restated in the library's own words; no code was copied.
- extracted: 2026-12-21
- result: 65 new atoms, 14 existing atoms gained a source (one more gained only a `conflicts` link),
  22 candidates skipped. New domains: `code`, `web`, `rails`.
- second pass (same day, same commit; upstream had not moved): 12 new atoms, 7 existing atoms gained
  a source, 13 candidates skipped. It read what the first inventory did not classify: CI workflows,
  lint configs and the custom lint rules they load, hook helper scripts, `.git-blame-ignore-revs`,
  `CONTRIBUTING.md`, and the developer-guide and JS-tooling sections the first pass skipped.
- command pass (2026-12-23, same commit), a second reading of the commands, skills and rules: 2 atoms new or
  first attested here, 0 existing atoms gained or kept a source, 2 rows skipped.

## Origin

The rules have no per-rule author or date. Almost all of them arrived in large squash-merged pull
requests (#1794, #1842, #1851) by one maintainer, who is also the owner of this library. Commit
authorship alone does not show who made a rule, so most are `origin: unknown`. Exceptions:

- `tooling/use-the-projects-package-manager`: `user`, from a commit by another maintainer whose
  message rebukes the agent for using npm (2025-07-07).
- `workflow/leave-the-dev-server-running`, `testing/prove-ui-changes-with-screenshots`: `user`, from
  a maintainer commit (2026-05-28) titled as adding browser notes for the agent and a note not to stop
  the environment.
- Atoms from `docs/ai_coding_styleguide.md`: `user`. The guide says it collects the review points that
  come up most often on pull requests, so it records human reviewers' rulings.

The library's owner can upgrade more of these to `user`.

## Files read

| path | lines | note |
|---|---|---|
| AGENTS.md | 261 | root rules, read whole |
| CLAUDE.md | 4 | pointer to AGENTS.md |
| .claude/commands/review-chat.md | 2 | pointer to AGENTS.md's review section |
| .agents/skills/branch-ui-diff/SKILL.md | 171 | `.claude/skills` is a symlink to `.agents/skills` |
| .agents/skills/branch-ui-diff/references/comparison-gallery.md | 75 | |
| .agents/skills/manual-testing/SKILL.md | 45 | |
| .githooks/pre-commit | 46 | guard |
| .pre-commit-config.yaml | 24 | same checks through the pre-commit framework |
| openspec/config.yaml | 52 | planning-tool rules |
| stryker.config.mjs | 44 | citing: header comment only |
| test/playwright/core_smoke.spec.ts, core_pages.spec.ts | 707 | citing: header comments only |
| docs/ai_coding_styleguide.md | 89 | mentioned; read whole (holds rules) |
| docs/screenshot_review.md | 129 | mentioned; read whole (the skills defer to it) |
| docs/js_tooling.md | 264 | mentioned; Incremental checks, PR policy, Property-based tests, StrykerJS |
| DEVELOPER_GUIDE.md | 1431 | mentioned; Run Tests (Vitest, pre-commit, Playwright E2E, perf benchmark, visual checks), Error-message policies, GET side-effect audit, Manual testing tracker |
| docs/manual-testing/README.md | 60 | mentioned; headings only |
| docs/todo/NOT-DOING.md | 147 | mentioned; headings only (a decision log) |
| .github/workflows/test.yml, mutation.yml, nightly-build.yml | 209 | second pass |
| .circleci/config.yml | 98 | second pass; an older CI running the same suites |
| eslint.config.mjs, scripts/eslint/*.mjs, config/stimulus_conventions_baseline.json | 270 | second pass: two custom lint rules and a ratchet baseline |
| config/javascript_lint_scope.mjs, scripts/filter_javascript_lint_paths.mjs | 160 | second pass |
| config/ci.rb, bin/ci | 30 | second pass |
| test/mutation/nightly.config.mjs | 15 | second pass |
| bin/install-git-hooks, bin/pre-commit-rubocop, bin/eslint-staged | 84 | second pass |
| .rubocop.yml, .editorconfig, .herb.yml, .database_consistency.yml, .vscode, .zed | 190 | second pass; tool settings only |
| .git-blame-ignore-revs | 15 | second pass |
| .github/CONTRIBUTING.md, PULL_REQUEST_TEMPLATE.md | 160 | second pass |
| test/playwright/case_helpers.ts | | second pass: the fixture comment only |
| DEVELOPER_GUIDE.md, more sections | | second pass: Pre-commit hooks, JS Lint, CSS Lint, Combined lint, Rubocop, All Tests, Dev Errata (dependencies, database), Partial inputs, Stimulus HTTP conventions, Turbo navigation, GET side-effect audit, Turbo on the case page, Stimulus conventions |
| docs/js_tooling.md, remaining sections | | second pass: Scope, Formatting conventions, Commands, Pre-commit, Editor, Vitest setup, Controller test fixtures, Unit test strategy |

## Files not read, and why

- `docs/todo/backlog.md` (1090 lines): a work list, not rules.
- `docs/app_structure.md`, `docs/data_mapping.md`, `docs/core_ui_implementation_reference.md`:
  descriptions of this codebase, named by the planning config as references.
- The rest of `DEVELOPER_GUIDE.md` (setup, debugging, troubleshooting, deployment, SSL and OpenID,
  the core event bus): project procedures and architecture. Its headings were skimmed for rules.
- `renovate.json`, `.stylelintrc.json`, `.deepsource.toml`, the Dockerfiles and compose files: tool
  and deployment configuration, not checked for rules.

## Stale references in the source

Three places cite rules files by a structure they no longer have; `CLAUDE.md` is now a one-line
pointer to `AGENTS.md`:

- `stryker.config.mjs` cites "CLAUDE.md § Tests";
- two Playwright specs cite "CLAUDE.md trap #5";
- `docs/js_tooling.md` (Formatting conventions) cites "`CLAUDE.md` § Agent checklist", which is now a
  section of `AGENTS.md`.

The source is also inconsistent in one place: `CONTRIBUTING.md` asks for every user-facing string in
translation files, while `.rubocop.yml` turns off the cop that checks this ("we are only english").

## Candidates

In the **source** column, both passes use these short names: `A` is `AGENTS.md`, `DG` is `DEVELOPER_GUIDE.md`, `JT` is `docs/js_tooling.md`, `styleguide` is `docs/ai_coding_styleguide.md`, `screenshot_review` is `docs/screenshot_review.md`, `gallery` is the branch-ui-diff skill's `references/comparison-gallery.md`, `openspec` is `openspec/config.yaml`, and a skill named alone (`manual-testing skill`, `branch-ui-diff`) is its `SKILL.md` under `.agents/skills/`. Other files are named by path. Text after a comma names the part of the file the row came from; a semicolon separates passages from different files. In **disposition**: `new` (a new atom was written), `merged` (the passage was added as a source to an existing atom), `split` (one passage became several atoms), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| A, Scope and change control, bullets 1-2; DG Error-message policies; openspec rules.proposal | new | workflow/preserve-behavior-unless-authorized | |
| A, Scope, bullet 2 sub-bullet; JT property tests; DG visual checks | new | testing/never-weaken-a-check-to-make-it-pass | three sources, one decision |
| A, Scope, bullet 3 | new | workflow/fix-forward-ask-before-rollback | |
| A, Scope, bullet 4; openspec rules.design | new | workflow/ask-before-structural-churn | |
| A, Scope, "Rules go in this repo"; Execution, "fix it in the actual project file" | merged | meta/rules-live-in-the-repo-not-agent-memory | |
| A, Scope, "each rule is stated once"; openspec context | new | meta/state-each-rule-once | |
| A, Documentation, "audience and authority" | new | meta/human-guides-own-shared-conventions | pattern |
| A, Scope, "retiring or consolidating a skill or doc" | new | meta/carry-standing-rules-when-retiring-a-doc | |
| A, Scope, "Preserve existing and imported documentation" | merged | writing/smallest-diff-no-churn | |
| A, Code Style, checklist opening ("do not reformat older lines") | merged | writing/smallest-diff-no-churn | |
| A, Execution, "Complete requested batches" | new | workflow/finish-the-batch-not-a-slice | |
| A, Execution, "Do not stage or unstage…" | merged | git/user-owns-the-index | adds cherry-pick/merge approval and the merge-tree incident |
| A, Execution, "Commit messages must describe the staged patch" | merged | git/read-the-diff-before-describing-it, git/check-the-index-each-turn | |
| A, Execution, last bullet; Code reviews, first paragraph | merged | workflow/no-subagents-without-permission | milder variant recorded |
| A, Execution, Docker run first bullet; Docker, exec/run bullets | new | tooling/run-commands-in-the-existing-dev-container | `stack: docker` |
| A, Execution, start/stop bullets; Docker, "Check before starting"; branch-ui-diff steps 1, 7 | new | workflow/leave-the-dev-server-running | |
| A, Docker, port bind error; multiple servers | new | safety/a-conflict-is-not-permission-to-stop-things | |
| A, Execution, "Do not change developer scripts…" | new | workflow/dont-change-dev-tooling-to-fit-agent-mistakes | |
| A, Docker, "Keep app immediately after docker compose exec" | new | tooling/shape-commands-to-match-the-allow-list | |
| A, Docker, permission denied, one elevated retry | merged | safety/a-hook-refusal-is-not-an-error-to-work-around | as a variant |
| A, Docker, rebuild commands after CSS/JS | skipped | | project commands |
| A, Shared agent skills | new | meta/one-skills-folder-for-every-tool | pattern |
| CLAUDE.md, .claude/commands/review-chat.md | merged | meta/one-rules-file-imported-per-tool | |
| A, Frontend, bullets 1-3; styleguide §10 | new | web/server-render-static-markup | |
| A, Frontend, per-surface bullet; openspec context | new | workflow/dont-unify-deliberate-differences | level 3 |
| A, Backend (versions, Solr JSONP, Turbo) | skipped | | project facts |
| A, JavaScript, Node 26 everywhere | new | tooling/one-runtime-version-everywhere | |
| A, JavaScript, yarn not npm | new | tooling/use-the-projects-package-manager | user, incident |
| A, JavaScript, last caller | new | code/no-dead-code | |
| A, Tests, run and lint commands (several) | skipped | | project commands |
| A, Tests, missing native dependency | new | testing/reinstall-locked-dependencies-before-reporting-a-blocker | related to, and in tension with, testing/environment-failure-is-not-a-product-failure |
| JT PR policy; stryker.config.mjs header | new | testing/new-logic-ships-with-its-test | the Stryker comment cites the policy as "CLAUDE.md § Tests", which no longer holds it |
| JT, nightly mutation workflow | new | testing/mutation-score-floor-in-ci | guard |
| A, Tests, property-based tests; JT | new | testing/property-tests-for-crisp-invariants | |
| A, property tests "break the code"; JT; DG visual suite | new | testing/prove-a-new-check-can-fail | |
| A, Tests, cross-language contracts | new | testing/shared-fixture-for-cross-language-contracts | |
| A, Tests, Stryker and Mutant incremental | new | testing/mutation-testing-runs-incrementally | |
| A, Rails, concurrent suites; E2E, concurrent invocations; DG serial | new | testing/concurrent-runs-share-no-writable-state | |
| A, Rails, RAILS_ENV for scratch checks | new | testing/set-and-verify-the-test-environment-before-fixtures | |
| A, E2E, key action; manual-testing skill, Driving scenarios | new | testing/checks-perform-the-key-action | |
| A, E2E, afterAll; DG cleanup; screenshot_review ledger | new | testing/tests-on-shared-data-clean-up-after-themselves | the leaked-users incident comes from the "state the rule" bullet |
| DG, "Screenshot only what the static fixture controls", fixture id drift, baseline updates | new | testing/screenshot-tests-capture-only-fixture-controlled-content | |
| A, Manual testing tracker, bullets 1-4; manual-testing skill | new | testing/keep-manual-scenarios-mapped-to-code | |
| A, Manual testing tracker, "Feature parity"; openspec rules.tasks | merged | docs/code-change-updates-its-docs-in-the-same-change | |
| manual-testing skill, Recording results; gallery; screenshot_review | new | testing/record-only-the-coverage-actually-run | |
| manual-testing skill, Sampling; DG tracker; branch-ui-diff steps 3-4 | new | testing/sample-browser-checks-per-batch | |
| manual-testing skill, When behavior differs | new | testing/compare-with-the-old-version-before-calling-it-a-regression | |
| manual-testing skill, the AngularJS source commit | skipped | | project history |
| A, Documentation, docs folder, data model and structure pointers | skipped | | project layout |
| A, Documentation, backlog items rated P I C | skipped | | project's backlog format |
| A, Documentation, remove done entries | merged | docs/todo-files-hold-only-open-work | |
| A, Documentation, archive plans after acceptance criteria | merged | docs/completed-work-moves-to-the-archive | |
| A, Documentation, NOT-DOING; openspec rules.proposal | new | docs/keep-a-not-doing-list | |
| A, Documentation, "State the rule, not the incident" | new | meta/state-the-rule-not-the-incident | `personal`; conflicts with meta/a-rule-carries-its-incident |
| A, Code Style, project helper, predicate naming, no SCSS | skipped | | project conventions; predicate naming is a linter's job |
| A, Code Style, relative URLs | new | web/relative-urls-for-subpath-mounting | |
| A, Code Style, BS5 spacing; styleguide §10 colors | new | web/design-tokens-not-literals | |
| styleguide §10, accessibility | new | web/new-ui-meets-wcag-aa | |
| A, Code Style, Agent checklist | new | code/style-from-config-then-guidelines-then-code | |
| A, Code Style, run lint yourself before finishing | new | testing/run-the-commit-hook-checks-before-handing-over | |
| .githooks/pre-commit, .pre-commit-config.yaml, DG Pre-commit hooks | new | tooling/versioned-pre-commit-hook-installed-by-setup | guard |
| A, Code Style, importmap paths, Vitest stubs, RuboCop options | skipped | | project tooling |
| A, Bootstrap 5 on core, root font size and layer bleed | skipped | | project CSS; kept as the incident in web/check-rendered-visibility-not-presence |
| A, Bootstrap 5 on core, "Verify visually" | new | web/check-rendered-visibility-not-presence | |
| test/playwright/core_smoke.spec.ts, core_pages.spec.ts; DG popover_visibility | new | web/check-rendered-visibility-not-presence | first filed as a guard of its own, merged 2026-12-26; specs cite "CLAUDE.md trap #5", now stale |
| A, UI changes, Playwright MCP isolation and browser_close; branch-ui-diff browser concurrency | new | tooling/one-isolated-browser-per-agent-session | |
| A, UI changes, "prove the behavior with Playwright MCP screenshots" | new | testing/prove-ui-changes-with-screenshots | |
| screenshot_review, "Capturing a screenshot is not verifying it"; A, PR screenshots; gallery | new | testing/look-at-every-screenshot-you-cite | |
| gallery, matching state; screenshot_review, settling and diff boxes | new | testing/match-state-before-comparing-screenshots | |
| screenshot_review, "Never overwrite a capture", pair halves; gallery originals | new | testing/never-overwrite-evidence | |
| A, UI changes, visual suite and capture history | skipped | | project procedure |
| A, UI changes, deferred Playwright tools | new | tooling/search-deferred-tools-before-calling-one-missing | |
| A, UI changes, sandbox login | skipped | | project fixture; credentials not copied |
| A, Screenshots in pull requests; screenshot_review branch comparison | new | review/pr-screenshots-for-visible-changes | procedure |
| A, Code reviews, perspectives | merged | review/role-played-review-panel | |
| A, Code reviews, report format | new | review/findings-first-by-severity | |
| branch-ui-diff, two instances vs flipping files; gallery separate worktree | new | testing/compare-versions-side-by-side-not-in-place | |
| branch-ui-diff, concurrency guardrail; screenshot_review | new | safety/check-other-sessions-before-resetting-shared-state | |
| branch-ui-diff step 5, "read that log, don't retry blindly" | merged | testing/read-the-log-never-rerun-to-read | |
| branch-ui-diff, mtime and `find -newermt` | skipped | | shell detail |
| screenshot_review, `git diff HEAD` includes staged changes | skipped | | git detail |
| screenshot_review, viewer, recapture, history registry | skipped | | project tooling |
| styleguide §1 | new | code/reuse-the-helper-that-exists | |
| styleguide §2 | new | rails/query-through-active-record | |
| styleguide §3 | new | rails/record-rules-are-model-validations | |
| styleguide §4 | new | rails/permitted-params-live-in-controllers | |
| styleguide §5 | skipped | | generic "share code"; too general to act on |
| styleguide §6 | new | code/one-word-per-concept | |
| styleguide §7 | new | code/single-source-for-shared-values | |
| styleguide §8 | skipped | | taste, linter territory |
| styleguide §9, bullets 1-2 | new | code/kiss | |
| styleguide §9, `PR:` comments | new | code/mark-review-only-comments | |
| styleguide preamble; openspec rules.design | split | code/follow-an-existing-pattern-and-name-it, meta/each-style-rule-names-an-example | split in review |
| openspec/config.yaml | merged | meta/planning-tool-config-carries-artifact-rules | variants listed |
| openspec/config.yaml, as evidence of adoption | merged | workflow/use-openspec-for-significant-work | added 2026-12-21 |
| DG, perf benchmark | new | testing/benchmark-with-interleaved-runs | |
| JT, clear lint caches after plugin changes | skipped | | tool detail |
| docs/todo/NOT-DOING.md | skipped | | decision log; used only as the example for docs/keep-a-not-doing-list |

### Second pass

| source | disposition | atom | note |
|---|---|---|---|
| scripts/eslint/stimulus_conventions.mjs, its baseline; DG Stimulus conventions, closing paragraph | new | tooling/lint-ratchet-with-a-per-file-baseline | guard; enforces part of web/server-render-static-markup |
| scripts/eslint/json_helpers.mjs; eslint.config.mjs `quepid-http` block; DG Stimulus HTTP conventions, opening | new | tooling/encode-a-house-convention-as-a-lint-rule | pattern, level 3 |
| .git-blame-ignore-revs; JT Formatting conventions | new | git/bulk-reformat-in-its-own-commit | |
| bin/pre-commit-rubocop; DG Pre-commit hooks | new | tooling/pick-the-instance-that-belongs-to-this-checkout | level 3, from the hook's container choice |
| .github/workflows/test.yml `--network none`, Ollama job; mutation.yml | new | testing/unit-tests-run-with-the-network-off | guard |
| JT "Spec rule sets"; DG Turbo navigation, last bullet; DG baseline increases; CONTRIBUTING rubocop bullets | new | code/every-exception-carries-its-reason | four passages, one decision |
| DG Stimulus HTTP, "No injected transports"; JT Controller test fixtures, last paragraph | new | code/no-test-hooks-in-production-code | `stack: javascript` |
| DG dependency checklist, step 5 | new | testing/smoke-test-the-app-after-a-dependency-bump | |
| config/javascript_lint_scope.mjs; JT Scope; test.yml lint-security comment | new | tooling/one-definition-of-what-gets-checked | pattern |
| DG Partial inputs | new | rails/partials-declare-their-locals | converts touched partials: a narrow exception to writing/smallest-diff-no-churn |
| DG Turbo navigation, paragraphs one and two | new | code/fix-the-fault-not-the-mechanism | level 3 |
| eslint.config.mjs `vitest/no-focused-tests`; JT Spec rule sets | new | testing/focused-tests-fail-lint | guard |
| test/mutation/nightly.config.mjs; mutation.yml | merged | testing/mutation-score-floor-in-ci | adds: threshold a little under the current score |
| JT, "run the full yarn lint:js command before finishing" | merged | testing/run-the-commit-hook-checks-before-handing-over | adds: the hook sees staged files only |
| test/playwright/case_helpers.ts, fixture comment | merged | testing/screenshot-tests-capture-only-fixture-controlled-content | adds: recorded responses, not the live service |
| DG Modifying the database | merged | docs/code-change-updates-its-docs-in-the-same-change | adds: derived artifacts |
| DG dependency checklist, step 1 | merged | tooling/one-runtime-version-everywhere | source and variant |
| DG Stimulus conventions, bullets 4-5 | merged | web/server-render-static-markup | adds: browser-built rows clone a server template |
| bin/install-git-hooks | merged | tooling/versioned-pre-commit-hook-installed-by-setup | source only |
| test.yml, push vs fork pull_request split | skipped | | CI plumbing for one host |
| test.yml lint-security, Brakeman and gem audits | skipped | | standard security scanning, not an agent practice |
| PULL_REQUEST_TEMPLATE.md | skipped | | stock template |
| CONTRIBUTING, branch names, commit message form, i18n, review turnaround | skipped | | human team process for this project |
| DG Turbo navigation, status codes, confirm placement, before-cache, stream broadcasts | skipped | | framework usage for one stack |
| DG Turbo on the case page, "who owns the state decides how a region re-renders" | skipped | | architecture of this app; could become a `web` atom if another source says it |
| DG Stimulus conventions, targets/values/outlets, keyed rows, id comparison helper | skipped | | framework idioms and project helpers |
| DG GET side-effect audit | skipped | | an audit of this app's routes |
| DG dependency checklist, step 6 (keep the bot's grouping rules in step) | skipped | | project tooling |
| JT, run Vitest in the container (native bindings) | skipped | | project fact; covered by tooling/run-commands-in-the-existing-dev-container |
| JT, stylelint --fix before Prettier | skipped | | tool-order detail |
| JT Controller test fixtures, builder and markup-wiring specs | skipped | | project test helpers |
| .rubocop.yml, .herb.yml, .database_consistency.yml, .editorconfig, .vscode, .zed | skipped | | tool settings; the reasons on disabled cops support code/every-exception-carries-its-reason |

## Candidates, command pass

Where this table and an earlier one disagree about a passage, this one holds. The commit read is still current for these files on the main branch.

| source | disposition | atom | note |
|---|---|---|---|
| .agents/skills/branch-ui-diff/SKILL.md, Steps | new | testing/compare-a-branch-with-its-base-on-screen |  |
| .agents/skills/manual-testing/SKILL.md, whole skill | new | testing/run-the-manual-scenarios-that-are-due | also from davidshq/tasks-api |
| review-chat command | skipped |  | a pointer to AGENTS.md |
| branch-ui-diff, concurrency guardrail, mtime comparison | skipped |  | covered by the atoms the first pass took from it |

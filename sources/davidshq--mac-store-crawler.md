# Source report: davidshq/mac-store-crawler

- repo: https://github.com/davidshq/mac-store-crawler (private), read from a local checkout with uncommitted changes to its
  changelog and some documents
- commit read: `170bedcc08875de3b6db18f0ff720365a5c9e76c` (2026-06-07)
- license: none found. The library owner's own repo, so text is kept close to the source where useful.
- extracted: 2026-12-22
- result: cited by 26 new atoms, some shared with the other mac-project repos; 8 existing atoms
  gained a source; 16 rows skipped
- second pass (2026-12-23, same commit), of guides and decision records: 11 atoms new or first attested here,
  4 existing atoms gained a source, 4 rows skipped.
- command pass (2026-12-23, same commit), a second reading of the commands, skills and rules: 1 atom new or
  first attested here, 0 existing atoms gained or kept a source, 2 rows skipped.
- 1 of the skipped passages is not listed, because the repo is private.

## Origin

Every commit has the same author, so authorship says nothing about whether a person or an agent wrote a
rule. Atoms are `origin: unknown` unless the text itself says who asked for it. The database safety rules are dated by the commits that
added them, `ca8e8bc` and `3f16540` (2026-04-06). The first tells the incident.

## Files read

| path | note |
|---|---|
| AGENTS.md, CLAUDE.md, README.md, CONTRIBUTING.md | read whole |
| .cursor/rules/ (its own rules) | read whole |
| .cursor/commands/recurring-checks.mdc, update-doc.mdc | read whole |
| .cursor/skills/database-ops, pragmatic-doc-review | read whole |
| docs/dev/CHAT_LESSONS_KB.md | read whole |
| tests/helpers/pg-integration-env.ts | read whole |
| tests/e2e/helpers/pg-e2e-db.ts | the guard only |
| eslint.config.js, .github/workflows/ci.yml, dependabot.yml | read whole |
| docs/dev/CODE_STANDARDS.md, RATE_LIMIT_BEST_PRACTICES.md, STANDALONE_SCRIPT_LIFECYCLE.md, TESTING.md | second pass |
| docs/dev/DB_FACADE.md, DEPENDENCY_INJECTION.md | second pass |
| docs/dev/DASHBOARD_AUTH.md (authentication) | second pass |
| docs/manual/DATA_QUARANTINE.md, MAINTENANCE.md, ONE_OFF_BACKFILLS.md | second pass |
| docs/deployment/PRODUCTION_CHECKLIST.md | second pass |
| docs/log_analysis/MUTATION_TESTING_REPORT.md | second pass |

The shared `*-standards.mdc` rules and the linked review commands are in the report for `davidshq/mac-ai`.

## Candidates

### Rules, commands and skills

| source | disposition | atom | note |
|---|---|---|---|
| CLAUDE.md and database-safety-local, rules 1, 2, 3, 5 | new | safety/name-the-production-database-even-when-it-is-local | incident; prints name and host only, since a connection URL holds the password |
| the same, rule 4 | new | testing/skip-and-say-so-when-the-test-service-is-missing |  |
| pg-integration-env.ts; pg-e2e-db.ts; its unit test | new | safety/destructive-test-helpers-check-the-database-name | guard |
| CLAUDE.md, Two databases | new | docs/spell-out-names-that-are-easily-confused | level 3: the principle under a project fact |
| CLAUDE.md, Mutation Testing, incremental | merged | testing/mutation-testing-runs-incrementally |  |
| CLAUDE.md, Mutation Testing, local only | new | testing/mutation-testing-stays-out-of-ci | `personal`; conflicts with testing/mutation-score-floor-in-ci |
| CLAUDE.md, Cursor rules mandatory | merged | meta/one-rules-file-imported-per-tool | variant |
| database-local, SQL layer; eslint.config.js, dynamic SQL | new | database/keep-sql-static-and-bind-the-values |  |
| eslint.config.js, restricted syntax | merged | tooling/encode-a-house-convention-as-a-lint-rule |  |
| design-review | merged | review/role-played-review-panel | a panel for interface work |
| documentation-maintenance | merged | docs/code-change-updates-its-docs-in-the-same-change |  |
| documentation-local | skipped |  | where one dashboard's patterns are documented |
| error-handling-local | new | code/errors-keep-their-cause-and-are-never-swallowed | with mac-ai |
| configuration | new | code/read-settings-through-one-module |  |
| configuration, Adding New Configuration | new | docs/document-each-new-environment-variable |  |
| configuration, dependency injection | skipped |  | one codebase's design |
| test.mdc, do not remove failing tests | merged | testing/never-weaken-a-check-to-make-it-pass |  |
| test.mdc, one at a time | new | testing/fix-failing-tests-one-at-a-time |  |
| test.mdc, tests before consolidating | merged | code/extract-on-the-second-copy |  |
| test.mdc, keep tests in sync | skipped |  | covered by testing/new-logic-ships-with-its-test |
| testing-local, code-style-local, project-standards, engineering-principles | skipped |  | layout, commands and paths of one codebase |
| CODE conventions in CONTRIBUTING.md | skipped |  | Conventional Commits and set-up steps, with no reason given |
| command recurring-checks | new | meta/review-the-rules-and-dependencies-periodically | with mac-ai |
| command recurring-checks, comment on alwaysApply | skipped |  | a quirk of one tool |
| skill pragmatic-doc-review | new | review/rate-each-item-for-priority | with app-store-scraper-ts |
| skill database-ops | skipped |  | scripts and folders of one codebase |
| ci.yml, dependabot.yml | skipped |  | standard set-up |

### Lessons file

| source | disposition | atom | note |
|---|---|---|---|
| How to Use; form of the entries | new | docs/keep-a-lessons-file | with mac-ai |
| Reviews credentials are not the catalog's | new | docs/spell-out-names-that-are-easily-confused |  |
| Double cast to validated coercion | new | typescript/no-any-in-typescript |  |
| Auth validation before protected content | new | web/clear-stored-auth-on-sign-out | incident |
| WCAG AA contrast and focus | merged | web/new-ui-meets-wcag-aa | incident |
| Common Crawl 403; errors need statusCode | new | code/retries-are-bounded-and-only-for-transient-errors |  |
| fetch and res.json(); 302 embeds the login | new | web/check-a-response-before-parsing-it-as-json | incidents |
| Native fetch | new | sourcing/check-maintenance-before-adding-a-dependency | prefer the platform's own API |
| Strict numeric validation | new | typescript/parse-numbers-strictly | incident |
| Reset singletons | new | testing/reset-module-singletons-between-tests | incident |
| Never use the production catalog in tests | new | safety/name-the-production-database-even-when-it-is-local | the same rule as CLAUDE.md, not cited again |
| Controller mocks; module relocation | new | testing/mocks-match-the-real-shape | incidents |
| Expectations against intent | new | testing/do-not-weaken-the-product-to-pass-a-test | incident |
| runAllTimersAsync | new | testing/assert-outcomes-not-timer-steps |  |
| Screenshot sync idempotency | new | code/batch-jobs-state-their-failure-strategy | incident |
| Checkpoints propagate errors | new | code/errors-keep-their-cause-and-are-never-swallowed | incident |
| List state and back | new | web/list-state-survives-the-detail-page | incident |
| Child listeners; error and exit | new | code/child-process-handlers-settle-once | two incidents, one handler pair |
| Strict equality | skipped |  | a lint rule already states it, and app-store-scraper-ts asks for the opposite (`!= null`) |
| Cooldown tracker; lazy config proxy; module-scoped callbacks; boolean parsing | skipped |  | one component's bug; the general form is a platitude |
| Empty response or zero new apps | skipped |  | one crawler's metrics |
| Prettier config in a multi-root workspace | skipped |  | an editor setting |
| node --watch and stale routes | skipped |  | safety/a-conflict-is-not-permission-to-stop-things covers finding who holds a port |
| Express wildcards, Eta, htmx, chart feed | skipped |  | one library's version, or removed code |
| Other Vitest notes | skipped |  | details of one test runner |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/dev/STANDALONE_SCRIPT_LIFECYCLE.md, Rules; Async scripts with a manual `Promise` chain | new | code/clean-up-before-process-exit |  |
| docs/manual/DATA_QUARANTINE.md, How It Works; Suspicious Data Rules | new | code/hold-back-a-suspicious-update |  |
| docs/dev/CODE_STANDARDS.md, Boolean-like values for PostgreSQL | new | code/parse-true-and-false-explicitly |  |
| docs/dev/DASHBOARD_AUTH.md, Session secret | new | code/refuse-to-start-with-a-default-secret |  |
| docs/manual/DATA_QUARANTINE.md, First occurrence; Repeat occurrences | new | code/report-a-repeated-problem-once | also from davidshq/obsidian-plugins-advanced |
| docs/manual/ONE_OFF_BACKFILLS.md, Clear ETL lock (`stats.etl_running`) | new | code/scheduled-runs-hold-a-lock | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| docs/dev/STANDALONE_SCRIPT_LIFECYCLE.md, Signal handling (SIGINT / SIGTERM) | new | code/shut-down-cleanly-on-a-signal |  |
| docs/dev/RATE_LIMIT_BEST_PRACTICES.md, 3. Adaptive throttling (batch fetchers); 4. Circuit breaker (batch fetchers) | new | code/stop-calling-a-service-that-keeps-failing |  |
| docs/dev/TESTING.md, Pragmatic Approach; Disabling Mutants | new | testing/fix-only-mutants-that-show-a-real-gap |  |
| docs/dev/TESTING.md, Regression Guards | new | testing/noisy-timings-report-exact-sizes-block | folded in from performance-guards-use-medians-and-wide-limits 2026-12-23 |
| docs/dev/TESTING.md, Pragmatic Approach | new | testing/test-each-side-of-a-compound-condition |  |
| docs/dev/CODE_STANDARDS.md, Magic Numbers | merged | code/a-number-shows-where-it-comes-from |  |
| docs/dev/RATE_LIMIT_BEST_PRACTICES.md, 5. Per-endpoint isolation; Multi-process warning | merged | code/one-rate-budget-for-all-callers |  |
| docs/dev/CODE_STANDARDS.md, User-Supplied Numeric Input | merged | typescript/parse-numbers-strictly |  |
| docs/dev/RATE_LIMIT_BEST_PRACTICES.md, 1. Treat 403 as rate limiting; 2. Exponential backoff with jitter | merged | code/retries-are-bounded-and-only-for-transient-errors |  |
| CODE_STANDARDS.md, naming, imports, formatting, commit types, "Failed to" prefix | skipped |  | house style |
| DB_FACADE.md; DEPENDENCY_INJECTION.md | skipped |  | the interface of one module; an injection container, which code/no-test-hooks-in-production-code argues against |
| TESTING.md, set-up, mocks, factories, commands | skipped |  | how to use one test set-up |
| PRODUCTION_CHECKLIST.md; ONE_OFF_BACKFILLS.md, the other scripts; MAINTENANCE.md | skipped |  | steps for one product |

## Candidates, command pass

Where this table and an earlier one disagree about a passage, this one holds.

| source | disposition | atom | note |
|---|---|---|---|
| .cursor/commands/update-doc.mdc, whole command | new | docs/bring-a-document-up-to-date | also from davidshq/mac, davidshq/mac-ai |
| recurring-checks command; pragmatic-doc-review skill | skipped |  | already procedures: meta/review-the-rules-and-dependencies-periodically, review/rate-each-item-for-priority |
| database-ops skill | skipped |  | scripts and folders of one codebase |

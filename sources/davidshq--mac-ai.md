# Source report: davidshq/mac-ai

- repo: https://github.com/davidshq/mac-ai (private), read from a local checkout
- commit read: `e1086efd969d0c5e057256eecabb0864340038b1` (2026-04-08)
- license: none found. The library owner's own repo, so text is kept close to the source where useful.
- extracted: 2026-12-22
- result: cited by 37 new atoms, some shared with the other mac-project repos; 11 existing atoms
  gained a source; 20 rows skipped
- command pass (2026-12-23, same commit), a second reading of the commands, skills and rules: 7 atoms new or
  first attested here, 0 existing atoms gained or kept a source, 4 rows skipped.

## Origin

Every commit has the same author, so authorship says nothing about whether a person or an agent wrote a
rule. Atoms are `origin: unknown` unless the text itself says who asked for it.

## How it relates to the other mac-project repos

This repo holds rules only. Its `*-standards.mdc` files are linked or copied into `davidshq/mac`,
`davidshq/mac-store-crawler`, `davidshq/mac-curate` and `davidshq-contribute/app-store-scraper-ts`. The copies
are byte for byte the same, so a shared rule counts as one source, this one. Those repos are cited only for
files of their own.

## Files read

| path | note |
|---|---|
| .cursor/rules/README.md | read whole |
| .cursor/rules/*-standards.mdc (24 files) | read whole |
| .cursor/commands/*.md (6 files) | read whole |
| .cursor/skills/update-doc/SKILL.md | read whole |

## Files not read, and why

- Nothing agent-facing was left out.

## Candidates

### Rules

| source | disposition | atom | note |
|---|---|---|---|
| ai, Date and Time | merged | writing/use-todays-date-from-the-system |  |
| ai, Documentation and System-Specific Recommendations | merged | sourcing/check-outside-facts-in-their-source | widened to configuration and setup advice |
| ai, Postponed Items Check; documentation, Postponed enhancements | merged | docs/keep-a-not-doing-list | variant |
| ai, Type Safety; typescript, Avoid any | new | typescript/no-any-in-typescript |  |
| ai, Deprecated APIs and React 19 event types | merged | code/no-new-uses-of-deprecated-apis | variant: replaces simple cases on sight |
| ai, Running Tests | new | testing/rerun-outside-the-sandbox-before-giving-up |  |
| chat-lessons | new | docs/keep-a-lessons-file | pattern |
| database, SQL injection, binding, wildcards | new | database/keep-sql-static-and-bind-the-values |  |
| database, Transactions; dos-and-donts, multi-step deletes | new | database/multi-step-writes-are-atomic |  |
| database, Performance | skipped |  | general database advice |
| dependency-selection | new | sourcing/check-maintenance-before-adding-a-dependency |  |
| documentation, opening | merged | docs/code-change-updates-its-docs-in-the-same-change |  |
| documentation, Changelogs | merged | docs/changelog-entry-ships-with-the-change | completed work only; which changelog in a multi-repo workspace |
| documentation, changelog tense and layout | skipped |  | style of one project's changelog |
| documentation, Long documentation | new | docs/restructuring-moves-facts-never-drops-them | the rest of the section is general writing advice |
| documentation-comments | skipped |  | general JSDoc advice; the library has comment atoms |
| dos-and-donts, regenerate generated types | merged | docs/never-hand-edit-generated-files |  |
| dos-and-donts, data client from the wrong layer | new | web/only-the-data-layer-calls-the-backend | with davidshq/mac and mac-curate |
| dos-and-donts, gate non-essential tracking | new | web/tracking-waits-for-consent-and-stops-with-it | with davidshq/mac |
| dos-and-donts, the rest | skipped |  | pointers to other rules in this repo |
| engineering, Tests and production code | new | testing/do-not-weaken-the-product-to-pass-a-test | the incident is in davidshq/mac |
| engineering, YAGNI, DRY with discretion, readability, structure, stay on target | skipped |  | principles with no trigger and no action; an agent could not be shown to have broken them |
| error-handling, logging, causes, async | new | code/errors-keep-their-cause-and-are-never-swallowed |  |
| error-handling, Partial failure | new | code/batch-jobs-state-their-failure-strategy |  |
| error-handling, Retries | new | code/retries-are-bounded-and-only-for-transient-errors |  |
| github-issue-lifecycle | new | workflow/track-significant-work-in-an-issue | `personal` |
| github-issues (rule and command) | new | workflow/file-the-issue-yourself-after-a-duplicate-search | procedure |
| os | skipped |  | PowerShell on Windows, bash elsewhere: current tools state the shell themselves |
| nodejs-esm | skipped |  | general module and naming style |
| code-review | skipped |  | a checklist that points to the other rules; severity order is in review/findings-first-by-severity |
| security, custom persistence and sign-out | new | web/clear-stored-auth-on-sign-out |  |
| security, Error handling security | new | web/generic-message-only-for-wrong-credentials |  |
| security, Environment variables, third bullet | new | code/read-settings-through-one-module | with mac-store-crawler |
| security, Dependency security | new | tooling/scheduled-dependency-audit | the mechanism is in app-store-scraper-ts |
| security, XSS, PII, client rate limiting, the rest | skipped |  | general web security advice, or tied to one app's helper |
| supabase, Row Level Security | split | supabase/row-level-security-on-every-exposed-table, supabase/fast-row-level-security-policies | whether, and how to keep it fast |
| supabase, PostgREST Filter Sanitization | new | supabase/quote-values-in-postgrest-filters |  |
| supabase, Migration Immutability | new | database/migrations-are-immutable-once-created | conflicts with database/migrations-harden-when-another-database-runs-them |
| supabase, client, queries, real-time, performance | skipped |  | a summary of the product's documentation |
| testing, Vitest without RTL, never against production | new | safety/name-the-production-database-even-when-it-is-local | the incident is in mac-store-crawler |
| testing, Isolation | new | testing/reset-module-singletons-between-tests | with mac-store-crawler |
| testing, rejects | new | testing/assert-rejections-so-they-cannot-pass-silently | with davidshq/mac |
| testing, foo.test.ts beside foo.test.tsx | new | testing/no-ts-and-tsx-tests-of-the-same-name |  |
| testing, waitFor, locators | merged | testing/wait-on-state-and-freeze-the-clock |  |
| testing, Mutation testing | merged | testing/mutation-testing-runs-incrementally |  |
| testing, the rest | skipped |  | general Testing Library and Playwright practice |
| accessibility, principles, keyboard, contrast | merged | web/new-ui-meets-wcag-aa | visible focus added |
| accessibility, ARIA and form examples | skipped |  | a tutorial |
| react, State Management; zustand, stores and Query | new | react/server-state-stays-out-of-the-ui-store |  |
| react, Error boundary patterns | new | react/error-boundaries-at-page-section-and-item |  |
| react, callbacks in refs, focus only on open | skipped |  | a framework idiom |
| react, hooks, performance, router, the rest | skipped |  | a tutorial |
| tanstack-query, Query keys | new | web/query-keys-hold-every-input |  |
| tanstack-query, Optimistic updates | new | web/optimistic-updates-roll-back |  |
| tanstack-query, options, basics | skipped |  | a tutorial |
| tailwind, flex items and overflow | new | web/fix-overflow-at-the-flex-item |  |
| tailwind, Avoid Dynamic Classes | new | web/write-tailwind-class-names-in-full |  |
| tailwind, the rest | skipped |  | a tutorial |
| typescript, type guards | new | code/validate-data-where-it-enters | with app-store-scraper-ts |
| typescript, compiler options, generics, utility types | skipped |  | a tutorial |
| zustand, structure, persistence, middleware | skipped |  | a tutorial |
| troubleshooting | skipped |  | symptoms and fixes for one stack |
| README, When to use rules, skills, commands | merged | meta/place-each-convention-by-when-it-must-fire |  |
| README, Naming conventions; Consuming repos | new | meta/share-rules-between-repos-from-one-source | pattern |

### Commands and skills

| source | disposition | atom | note |
|---|---|---|---|
| review-session-changes; no-tests-review; quick-review | new | review/review-the-sessions-own-changes | procedure |
| monthly-review | new | meta/review-the-rules-and-dependencies-periodically | procedure |
| update-doc (command and skill) | skipped |  | one sentence, and pointers to the documentation rule |

## Candidates, command pass

Where this table and an earlier one disagree about a passage, this one holds.

| source | disposition | atom | note |
|---|---|---|---|
| .cursor/commands/update-doc.md, whole command; .cursor/skills/update-doc/SKILL.md, whole skill | new | docs/bring-a-document-up-to-date | also from davidshq/mac, davidshq/mac-store-crawler |
| .cursor/rules/testing-standards.mdc, Testing Library, Query priority; Playwright (E2E) | new | testing/find-elements-the-way-a-user-does |  |
| .cursor/rules/typescript-standards.mdc, Type safety principles | new | typescript/check-what-an-index-returns |  |
| .cursor/rules/typescript-standards.mdc, Discriminated unions for error shapes; Discriminated unions (state and data) | new | typescript/one-tag-field-tells-variants-apart |  |
| .cursor/rules/react-standards.mdc, Protected Route Patterns | new | web/a-route-guard-waits-for-the-sign-in-check | also from davidshq/mac |
| .cursor/rules/zustand-standards.mdc, Persistence | new | web/give-stored-state-a-version |  |
| .cursor/rules/troubleshooting-standards.mdc, Component not updating after store state change; .cursor/rules/zustand-standards.mdc, Subscriptions and lifecycle | new | react/subscribe-to-the-part-of-the-store-you-show |  |
| github-issues, monthly-review commands | skipped |  | already procedures: workflow/file-the-issue-yourself-after-a-duplicate-search, meta/review-the-rules-and-dependencies-periodically |
| no-tests-review, quick-review, review-session-changes commands | skipped |  | covered by the review atoms, which already cite it |
| react, lazy routes, image fallbacks, performance targets, prefetching; tailwind, the rest | skipped |  | general framework advice, with no case where an agent got it wrong |
| security, client-side rate limiting | skipped |  | the source calls it optional; the server limit is what protects |

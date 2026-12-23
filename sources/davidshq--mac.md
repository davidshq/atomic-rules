# Source report: davidshq/mac

- repo: https://github.com/davidshq/mac (private), read from a local checkout
- commit read: `27dadf95e08d445bd2863c67a4737a08664d9933` (2026-06-05)
- license: none found. The library owner's own repo, so text is kept close to the source where useful.
- extracted: 2026-12-22
- result: cited by 30 new atoms, some shared with the other mac-project repos; 13 existing atoms
  gained a source; 23 rows skipped
- second pass (2026-12-23, same commit), of guides and decision records: 29 atoms new or first attested here,
  26 existing atoms gained a source, 8 rows skipped.
- command pass (2026-12-23, same commit), a second reading of the commands, skills and rules: 8 atoms new or
  first attested here, 0 existing atoms gained or kept a source, 4 rows skipped.
- 4 of the skipped passages are not listed, because the repo is private.

## Origin

Every commit has the same author, so authorship says nothing about whether a person or an agent wrote a
rule. Atoms are `origin: unknown` unless the text itself says who asked for it. The one exception is `AGENTS.md`, "Learned User Preferences", which is `user`.

## Files read

| path | note |
|---|---|
| AGENTS.md, CLAUDE.md | read whole |
| .cursor/rules/README.md, *-local-standards.mdc (14 files) | read whole |
| .cursor/skills/*/SKILL.md (8 skills) | read whole |
| .github/copilot-instructions.md | read whole |
| .husky/pre-commit, post-checkout | read whole |
| scripts/check-supabase-sync.sh, sync-mac-ai-cursor-rules.sh | read whole |
| eslint.config.js | read whole |
| .github/workflows/ci.yml, deploy.yml, e2e-tests.yml, smoke-e2e.yml | the last one's end was not read |
| docs/best-practices/LESSONS_LEARNED.md | read whole |
| docs/best-practices/ACCESSIBILITY, REACT, SUPABASE, TAILWIND and TANSTACK_BEST_PRACTICES.md | second pass |
| docs/dev/CODE_STYLE.md, REALTIME_PATTERNS.md, TESTING.md | second pass |
| docs/dev/ONBOARDING.md (up to authorization), POST_DEPLOY_TESTING_PLAN.md | second pass |
| docs/manual/DEPLOYMENT.md, MAINTENANCE.md, OPERATIONS.md | second pass |
| e2e-tests/visual/README.md, src/test/performance/README.md | second pass |

The shared `*-standards.mdc` rules and the six commands come from `davidshq/mac-ai` and are in its report.

## Candidates

### Rules, skills and mechanisms

| source | disposition | atom | note |
|---|---|---|---|
| AGENTS.md, Learned User Preferences | merged | review/review-the-repo-in-session-not-the-open-file | a command applies to the repo that changed |
| AGENTS.md, Learned Workspace Facts | skipped |  | facts about one app |
| CLAUDE.md, Mandatory | merged | meta/one-rules-file-imported-per-tool | variant without an import |
| CLAUDE.md, External docs | merged | writing/use-todays-date-from-the-system, sourcing/check-outside-facts-in-their-source |  |
| CLAUDE.md, Document learnings in the repo | merged | meta/rules-live-in-the-repo-not-agent-memory |  |
| CLAUDE.md, Mutation Testing | merged | testing/mutation-testing-runs-incrementally |  |
| ai-local, Postponed Items | merged | docs/keep-a-not-doing-list |  |
| ai-local and CLAUDE.md, Migrations | new | database/migrations-are-immutable-once-created | stricter than the library's other migration atom; conflict recorded |
| ai-local, GDPR Cookie Consent | new | web/tracking-waits-for-consent-and-stops-with-it |  |
| ai-local and post-commit-ui-browser, temporary screenshots | new | tooling/throwaway-screenshots-go-in-an-ignored-folder |  |
| post-commit-ui-browser, Workflow | merged | testing/prove-ui-changes-with-screenshots | variant |
| dos-and-donts-local, weaken production code | new | testing/do-not-weaken-the-product-to-pass-a-test | broken once in this repo |
| accessibility-local; testing-local, axe | new | testing/axe-check-in-component-and-page-tests | guard |
| testing-local, MailSlurp | new | testing/signup-tests-use-inboxes-that-exist |  |
| security-local, Auth persistence | new | web/clear-stored-auth-on-sign-out |  |
| supabase-local, Entry points and boundaries | new | web/only-the-data-layer-calls-the-backend |  |
| supabase-local, sanitizer | new | supabase/quote-values-in-postgrest-filters |  |
| responsive-layout-local, Verification | new | web/fix-overflow-at-the-flex-item | the overflow assertion; the header layout is one app's |
| project-local, commit subject | merged | writing/commit-messages-say-what-and-why |  |
| project-local, the rest | skipped |  | layout, commands, branches and conventions of one app |
| react, tailwind, tanstack-query, typescript, zustand, engineering (local) | skipped |  | paths and helper names of one app |
| skill chat-lessons | new | docs/keep-a-lessons-file | with mac-ai |
| skill update-doc, vendored copy | new | meta/share-rules-between-repos-from-one-source | why a link was not possible |
| skills accessibility, code-review, documentation-maintenance | skipped |  | paths for the shared rules |
| skill troubleshooting | skipped |  | symptoms of one stack |
| copilot-instructions.md | skipped |  | points to the rules |
| sync-mac-ai-cursor-rules.sh; .husky/post-checkout | new | meta/share-rules-between-repos-from-one-source | pattern |
| eslint.config.js, event types | merged | code/no-new-uses-of-deprecated-apis, tooling/encode-a-house-convention-as-a-lint-rule |  |
| eslint.config.js, cast to never | new | testing/mocks-match-the-real-shape |  |
| eslint.config.js, alias instead of parent imports | skipped |  | import style |
| ci.yml and deploy.yml, Verify build output | new | tooling/verify-the-bundle-holds-its-settings | guard |
| deploy.yml, Post-deploy health check | new | tooling/health-check-after-a-deploy | guard |
| deploy.yml, workflow_run trigger | new | safety/deploy-only-the-commit-ci-passed | guard; enforces safety/promote-only-a-tip-ci-passed |
| e2e-tests.yml, smoke-e2e.yml | skipped |  | set-up of one stack |

### Lessons file

| source | disposition | atom | note |
|---|---|---|---|
| any; as unknown as with runtime validation | new | typescript/no-any-in-typescript |  |
| Validate localStorage; sort fields per table | new | code/validate-data-where-it-enters |  |
| Narrowing in async, dynamic select, discriminated unions, cause lib option | skipped |  | compiler details |
| @ts-expect-error | new | typescript/expect-type-errors-do-not-ignore-them |  |
| Form submit typing | merged | code/no-new-uses-of-deprecated-apis | through mac-ai |
| Form fields, app shell, search sync, useWatch | skipped |  | one app's components |
| E2E: never copy env files | new | testing/test-setup-never-writes-env-files | incident |
| E2E: signup addresses | new | testing/signup-tests-use-inboxes-that-exist |  |
| E2E: event-based waits | merged | testing/wait-on-state-and-freeze-the-clock | retrying assertions added |
| E2E: fix the test over timeouts | merged | testing/never-weaken-a-check-to-make-it-pass |  |
| E2E: login helper, seed columns, CI gotchas, matching project | skipped |  | one stack's set-up |
| Mock structure; mock all keys | new | testing/mocks-match-the-real-shape |  |
| Async error tests | new | testing/assert-rejections-so-they-cannot-pass-silently |  |
| testA11y options and simplified mocks | new | testing/axe-check-in-component-and-page-tests |  |
| Other mocking, coverage and typing notes for Vitest | skipped |  | details of one test runner's version |
| Auth sign-in messages | new | web/generic-message-only-for-wrong-credentials |  |
| Error wrapper, duplicate notifications, null results, mutation factory | skipped |  | one app's helpers |
| URL protocol for href | new | web/check-a-links-protocol-before-rendering-it |  |
| Sentry on withdrawal; marketing preferences | new | web/tracking-waits-for-consent-and-stops-with-it |  |
| ESLint with Prettier; underscore parameters | skipped |  | tool configuration |
| prefers-reduced-motion | new | web/respect-reduced-motion |  |
| Query key structure | new | web/query-keys-hold-every-input |  |
| When to centralize invalidation | skipped |  | one app's balance |
| Recursive CTEs | skipped |  | one query's performance |
| Atomic multi-step mutations | new | database/multi-step-writes-are-atomic |  |
| State separation; state per context | new | react/server-state-stays-out-of-the-ui-store |  |
| Convert types at the data layer | new | web/only-the-data-layer-calls-the-backend |  |
| Optimistic updates | new | web/optimistic-updates-roll-back |  |
| Hook composition, circular stores, layout components, date library, null-safe rendering | skipped |  | general React practice |
| Wrap external libraries in hooks | skipped |  | contested, and the source gives no case where it paid off |
| Cross-tab lock, verify after write | skipped |  | one feature's algorithm; the Web Locks API is the general answer |
| Client-side rate limiting | skipped |  | one app's helper |
| Full-text search, direction of a comparison | new | code/show-an-example-beside-a-directional-comparison | incident |
| Full-text search, the other entries | new | postgres/compare-the-contract-when-a-function-replaces-a-query | five incidents, one decision |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Always Verify Database Mutations | new | supabase/a-write-confirms-the-row-it-changed |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Use RPC Functions for Aggregations | new | database/aggregate-in-the-database |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Use BEFORE UPDATE triggers for unforgeable audit attribution | new | postgres/audit-columns-are-stamped-by-the-database |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Audit All Queries When Changing RLS Policies | new | postgres/check-every-query-when-a-policy-changes |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Enforce fine-grained column scope with BEFORE UPDATE triggers | new | postgres/limit-which-columns-a-role-may-change |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Dedup Before Creating Case-Insensitive Unique Indexes; min(uuid) Not Available — Use array_agg Instead | new | postgres/merge-duplicates-before-a-stricter-unique-index |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Audit log RLS must match RBAC moderators | new | postgres/roles-that-act-can-write-the-audit-log |  |
| docs/manual/MAINTENANCE.md, Quarterly Documentation Review | new | docs/recurring-chores-show-when-they-are-due |  |
| docs/dev/TESTING.md, E2E skips: pragmatic triage | new | testing/find-the-cause-behind-many-skips |  |
| docs/best-practices/TANSTACK_BEST_PRACTICES.md, Use `createTestQueryClient` for Test Isolation | new | testing/fresh-query-client-per-test |  |
| src/test/performance/README.md, Bundle Size Tests (Required); Performance Benchmarks (Optional); docs/dev/TESTING.md, Performance Thresholds | new | testing/noisy-timings-report-exact-sizes-block |  |
| docs/dev/TESTING.md, E2E test IDs and flaky tests | new | testing/test-ids-change-with-the-interface |  |
| docs/dev/CODE_STYLE.md, Pre-commit hook (Husky) | new | tooling/run-the-installed-tool-not-a-bare-npx |  |
| docs/best-practices/TANSTACK_BEST_PRACTICES.md, Invalidate All Affected Queries After Mutations | new | web/query-keys-hold-every-input | folded in from a-change-refreshes-every-query-it-touches 2026-12-23 |
| docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md, Skip Links for Keyboard Navigation | new | web/a-skip-link-comes-first |  |
| docs/best-practices/REACT_BEST_PRACTICES.md, Avoid Object Literals in useEffect Dependencies; Avoid Callback Functions in useEffect Dependencies; docs/dev/REALTIME_PATTERNS.md, Key Design Decisions | new | react/callbacks-stay-out-of-effect-dependencies |  |
| docs/dev/REALTIME_PATTERNS.md, Key Design Decisions; Connection Health; docs/best-practices/SUPABASE_BEST_PRACTICES.md, Monitor Real-time Subscription Health | new | supabase/each-subscription-has-a-name-and-a-watched-status |  |
| docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md, Form Error Handling with ARIA | new | web/errors-are-tied-to-their-field |  |
| docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md, Logical Levels; Typically One Main Title, No Skipped Levels | new | web/headings-do-not-skip-levels |  |
| docs/best-practices/TAILWIND_BEST_PRACTICES.md, Use Fixed Aspect-Ratio Containers and object-fit | new | web/images-get-a-reserved-slot |  |
| docs/best-practices/REACT_BEST_PRACTICES.md, React.memo, useCallback, and useMemo | new | react/memoize-only-after-measuring |  |
| docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md, Always Use Semantic HTML First; Landmark Regions with aria-labelledby | new | web/native-elements-before-aria | also from davidshq/obsidian-plugins-advanced |
| docs/best-practices/REACT_BEST_PRACTICES.md, Exclude Sensitive Auth Fields from Persistence Hydration; docs/best-practices/SUPABASE_BEST_PRACTICES.md, Validate Session Expiration in Type Guards | new | web/never-restore-permissions-from-storage |  |
| docs/best-practices/TAILWIND_BEST_PRACTICES.md, Prefer Utilities in Markup Over @apply | new | web/no-apply-in-tailwind |  |
| docs/best-practices/TANSTACK_BEST_PRACTICES.md, Avoid duplicate error toasts (`withErrorHandling` + `onError`); docs/best-practices/SUPABASE_BEST_PRACTICES.md, Avoid Duplicate Error Notifications | new | web/one-place-reports-an-error |  |
| docs/best-practices/REACT_BEST_PRACTICES.md, Avoid Stale Closures in Rapid State Updates | new | react/rapid-handlers-read-the-latest-state |  |
| docs/dev/REALTIME_PATTERNS.md, Why invalidate instead of setQueryData?; docs/best-practices/TANSTACK_BEST_PRACTICES.md, Use `invalidateQueries` Over `setQueryData` When Unsure | new | web/refetch-when-a-live-event-arrives |  |
| docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md, Loading States Need Screen Reader Announcements | new | web/status-messages-are-announced | also from davidshq/obsidian-plugins-advanced |
| docs/dev/CODE_STYLE.md, Authorization (RBAC) | new | web/the-server-enforces-what-the-interface-hides |  |
| docs/best-practices/REACT_BEST_PRACTICES.md, Extract Repeated UI Patterns into Reusable Components | merged | code/extract-on-the-second-copy |  |
| docs/best-practices/TANSTACK_BEST_PRACTICES.md, Customize Retry Logic for Non-Retryable Errors | merged | code/retries-are-bounded-and-only-for-transient-errors |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Validate Supabase Data at Runtime | merged | code/validate-data-where-it-enters |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Optimize RLS Policies for Query Plan Caching | merged | supabase/fast-row-level-security-policies |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Never Modify Applied Migrations | merged | database/migrations-are-immutable-once-created |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Always Sanitize User Input in PostgREST Filters | merged | supabase/quote-values-in-postgrest-filters |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Storage RLS for avatars (`user-content`) | merged | supabase/row-level-security-on-every-exposed-table |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Set search_path on All Functions | merged | postgres/set-function-options-in-the-definition |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Admin Operations Require Service Role | merged | supabase/the-service-key-never-reaches-a-client |  |
| docs/dev/TESTING.md, Accessibility Testing | merged | testing/axe-check-in-component-and-page-tests |  |
| docs/dev/TESTING.md, CI visual review workflow | merged | testing/golden-files-change-only-on-purpose |  |
| docs/dev/TESTING.md, Mutation Testing | merged | testing/mutation-testing-runs-incrementally |  |
| docs/dev/TESTING.md, E2E tests requiring email confirmation | merged | testing/signup-tests-use-inboxes-that-exist |  |
| docs/dev/TESTING.md, E2E stability and consistency | merged | testing/wait-on-state-and-freeze-the-clock |  |
| docs/dev/POST_DEPLOY_TESTING_PLAN.md, Current state (inventory) | merged | tooling/health-check-after-a-deploy |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Always Clear Custom Auth Storage on Sign-Out | merged | web/clear-stored-auth-on-sign-out |  |
| docs/best-practices/TAILWIND_BEST_PRACTICES.md, Use Semantic Design Tokens | merged | web/design-tokens-not-literals |  |
| docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md, Trap Focus and Return Focus | merged | web/dialogs-hold-the-focus-and-give-it-back |  |
| docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md, Icon Buttons Must Have Accessible Names; Visible Focus on All Interactive Elements; WCAG AA Contrast Requirements | merged | web/new-ui-meets-wcag-aa |  |
| docs/best-practices/SUPABASE_BEST_PRACTICES.md, Never Call Supabase Directly from Components | merged | web/only-the-data-layer-calls-the-backend |  |
| docs/best-practices/TANSTACK_BEST_PRACTICES.md, Optimistic Updates: Implement Rollback | merged | web/optimistic-updates-roll-back |  |
| docs/best-practices/TANSTACK_BEST_PRACTICES.md, Always Use Query Key Helpers; Include All Variables That Affect Query Results | merged | web/query-keys-hold-every-input |  |
| docs/best-practices/TANSTACK_BEST_PRACTICES.md, TanStack Query Manages Server State | merged | react/server-state-stays-out-of-the-ui-store |  |
| docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md, WCAG AA Contrast Requirements | merged | web/status-is-never-shown-by-color-alone |  |
| docs/best-practices/TAILWIND_BEST_PRACTICES.md, Never Build Class Names with Template Literals | merged | web/write-tailwind-class-names-in-full |  |
| docs/dev/ONBOARDING.md, Code Quality Checks | merged | tooling/run-the-installed-tool-not-a-bare-npx |  |
| CODE_STYLE.md, naming, import order, formatting, JSDoc, log levels | skipped |  | house style, or covered by the linter |
| REACT_BEST_PRACTICES.md, form library, useWatch, admin modal state, library version changes | skipped |  | details of one library |
| SUPABASE_BEST_PRACTICES.md, relation types, dynamic select strings, maybeSingle, edge functions, manualChunks | skipped |  | details of one client library or bundler |
| ACCESSIBILITY_BEST_PRACTICES.md, toggle buttons and radio groups | skipped |  | the source allows both forms, so there is no rule to break |
| TAILWIND_BEST_PRACTICES.md, configuration, class order, spacing scale, dark mode | skipped |  | one framework's set-up, or style |
| TANSTACK_BEST_PRACTICES.md, status flags, staleTime, client wrapper | skipped |  | library details and one app's values |
| TESTING.md, tools, folder layout, examples, coverage numbers | skipped |  | how to use one test set-up |
| POST_DEPLOY_TESTING_PLAN.md, phases; OPERATIONS.md; DEPLOYMENT.md | skipped |  | a plan and steps for one site |

## Candidates, command pass

Where this table and an earlier one disagree about a passage, this one holds.

| source | disposition | atom | note |
|---|---|---|---|
| .cursor/rules/project-local-standards.mdc, Database Changes | new | database/write-and-check-a-migration | also from davidshq/tasks-api |
| .cursor/skills/update-doc/SKILL.md, whole skill | new | docs/bring-a-document-up-to-date | also from davidshq/mac-ai, davidshq/mac-store-crawler |
| .cursor/skills/chat-lessons/SKILL.md, whole skill | new | docs/record-the-lessons-of-a-session | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| .cursor/skills/deployment/SKILL.md, Local Testing Before Deployment; Deployment Checklist | new | testing/try-the-production-build-before-deploying |  |
| .cursor/skills/deployment/SKILL.md, SPA Routing; Page Not Found Errors | new | web/a-reload-works-on-every-client-side-route |  |
| .cursor/rules/security-local-standards.mdc, Protected routes | new | web/a-route-guard-waits-for-the-sign-in-check | also from davidshq/mac-ai |
| .cursor/skills/deployment/SKILL.md, Caching Strategy | new | web/cache-hashed-files-for-good-and-the-page-never |  |
| .cursor/skills/deployment/SKILL.md, Security Headers; netlify.toml, headers for "/*" | new | web/send-the-basic-security-headers |  |
| post-commit-ui-browser skill | skipped |  | covered by testing/prove-ui-changes-with-screenshots, which already cites it |
| troubleshooting skill | skipped |  | symptoms of one stack; the general ones are in the atoms on queries, stores and bundles |
| accessibility, code-review, documentation-maintenance skills | skipped |  | paths for the shared rules |

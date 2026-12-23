# Source report: davidshq/tasks-api

- repo: https://github.com/davidshq/tasks-api (private), read from a local checkout
- commit read: `e0bd83ff0bc878d154351aeecc645803329d93ac` (2026-12-20)
- license: none found. The library owner's own repo, so text is kept close to the source where useful;
  no code was copied.
- extracted: 2026-12-21
- result: 49 new atoms, 29 existing atoms gained a source, 3 more gained only a `conflicts` or `related`
  link, 21 candidates skipped. New domain: `database`.
- second pass (same day, same commit): 8 new atoms, 14 existing atoms gained a source, 3 more gained a
  link, 7 candidates skipped. It read the enforcement the first inventory missed (no file cites a rule in
  the form it looks for): the `check:*` gate scripts, the ESLint config and its generated class allowlist,
  the schema snapshot script, six ADRs the gates cite, and parts of `docs/testing/TESTING.md`.
- later addition (2026-12-21, same commit), for OpenSpec: 1 candidate skipped.
- third pass (2026-12-22, same commit): 1 new atom, from a Cursor stop hook the first two passes missed.
- fourth pass (2026-12-23, same commit), of the guides written for people: 6 atoms new or first attested here,
  3 existing atoms gained a source, 1 passage skipped.
- command pass (2026-12-23, same commit), a second reading of the commands, skills and rules: 10 atoms new or
  first attested here, 1 existing atom gained or kept a source, 5 rows skipped.
- 6 of the skipped passages are not listed, because the repo is private.

## Origin

Every rule file is in the owner's repo, but the repo's own decision record says rules are written after
incidents, mostly by agents, and commit authorship proves nothing here. So most atoms are
`origin: unknown`, with `backed_by: incident` where `docs/agent-rules-ledger.md` names the trigger, and
the date is the ledger's "added" date. `user` is used where the ledger records a user or maintainer
correction or request:

- `code/extract-on-the-second-copy` (the maintainer's DRY ruling, 2026-12-06);
- `workflow/weigh-build-refuse-wait-and-reuse-equally` (two corrections, 2026-10-03);
- `testing/offer-a-signed-in-view-of-the-change` (the user asked for it, 2026-11-01);
- `writing/ascii-only` (the user caught curly quotes and a math symbol, 2026-09-08/09);
- `web/critique-the-design-of-a-visible-change` (split in review from `testing/prove-ui-changes-with-screenshots`),
  `sourcing/check-outside-facts-in-their-source` and `web/ui-mockups-as-dated-html-files` (2026-11-02);
- the "small tweaks need no plan" addition to `workflow/design-docs-only-for-open-questions` (2026-11-02).

## Files read

| path | lines | note |
|---|---|---|
| AGENTS.md | 123 | read whole |
| .cursor/rules/*.mdc (61 files) | ~900 | read whole |
| .cursor/commands/backup.md, ccm.md, review-code.md, review-clients.md | 125 | |
| .cursor/skills/scratchpad-mockups, review-clients, extensions, production-cloud-promotion | 385 | read whole |
| .cursor/skills/supabase-migration/SKILL.md | 412 | headings, "Migrations are immutable", "DRY helpers" |
| openspec/config.yaml | 149 | read whole |
| .claude/settings.json | 19 | an allow-list; the scripts it names are not hooks |
| app/.husky/pre-commit, pre-push | 142 | read whole |
| scripts/sync-claude-from-cursor.sh | 247 | header only |
| scripts/verify-openspec-config.sh | 61 | header only |
| .github/workflows/ci.yml | 260 | job and step names |
| docs/agent-rules-ledger.md | 731 | read whole; the source of most origins and incidents |
| docs/adr/0052-agent-rules-as-versioned-code.md | 159 | read whole |
| docs/todo/MONITOR-FOR-WORTH.md | 175 | preamble, duties, template |
| docs/changelog/README.md | 69 | read whole |
| scripts/check-*.mjs, verify-*.mjs, check-p0-hygiene.sh (12 gates) | ~2,100 | second pass: header comments |
| scripts/dump-current-schema.sh, manual-test-status.mjs, verify-prod-advisors.sh | | second pass: header comments |
| app/eslint.config.js, app/eslint-semantic-classes.mjs | | second pass: restricted imports and syntax; generated allowlist |
| docs/adr/0013, 0037, 0044, 0049, 0053, 0063 | 395 | second pass: Decision sections |
| docs/testing/TESTING.md | 587 | second pass: Philosophy, Gate layers, Integration-gate subset, Flakiness, Do not automate |
| docs/adr/0006-openspec-spec-driven-development.md | 61 | later: read whole, for workflow/use-openspec-for-significant-work |

## Candidates

In the **source** column, `R <name>` stands for the rule file `.cursor/rules/<name>.mdc`, and `Ledger, <topic>` for that topic's entry in `docs/agent-rules-ledger.md`. Other files are named by path or by a short name that is clear from the files read above. Text after a comma names the part of the file the row came from; a semicolon separates passages from different files. In **disposition**: `new` (a new atom was written), `merged` (the passage was added as a source to an existing atom), `split` (one passage became several atoms), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| R no-auto-commit; R commit-message-only | new | git/commit-only-on-an-explicit-request | two incidents, one decision |
| R no-auto-commit, prior approval | merged | safety/a-yes-covers-one-action | |
| R no-revert-unrelated-work | new | safety/never-discard-changes-you-did-not-make | |
| R no-vm-mutation-without-permission, pipe trap | new | tooling/no-pipe-before-and-and-when-the-next-step-mutates | |
| R no-vm-mutation-without-permission, rest | merged | safety/check-other-sessions-before-resetting-shared-state, safety/a-yes-covers-one-action | |
| R no-secrets-in-git | split | safety/no-secrets-get-committed, safety/scan-the-diff-for-secrets-before-committing | rule and procedure; the rule split out in review |
| R edit-in-the-vm-not-the-host | split | safety/one-writable-checkout-per-branch, git/hook-refuses-writes-in-a-marked-clone | rule and guard |
| Ledger, three layers | merged | meta/enforce-a-rule-that-text-did-not-hold | |
| agent-vm/host-claude-settings.json | merged | safety/refuse-writes-to-read-only-paths | variant without a hook |
| R stay-in-the-primary-working-directory | new | tooling/never-leave-the-shell-in-another-directory | |
| R trunk-is-origin-main | new | git/judge-trunk-by-the-remote-branch | |
| R minimum-agent-instructions; Ledger preamble | new | meta/keep-a-rules-ledger | pattern; conflicts with meta/a-rule-carries-its-incident |
| ADR-0052, where a convention lives | new | meta/place-each-convention-by-when-it-must-fire | pattern |
| ADR-0052, gate, rule, or neither | new | meta/enforce-a-rule-that-text-did-not-hold | folded in from gate-invariants-keep-judgment-in-prose 2026-12-22 |
| R guidance-in-repo-not-memory (second paragraph); sync script; ADR-0052 | new | meta/generate-tool-copies-from-one-canonical-tree | pattern; third arrangement in the library |
| R guidance-in-repo-not-memory (first paragraph) | merged | meta/rules-live-in-the-repo-not-agent-memory | |
| R monitor-for-worth; MONITOR-FOR-WORTH.md | new | docs/keep-a-monitor-for-worth-list | pattern |
| R not-doing | merged | docs/keep-a-not-doing-list | near-miss clause |
| R living-histories | new | docs/append-only-histories-are-never-rewritten | narrow exception to docs/todo-files-hold-only-open-work |
| R living-histories, Ran / Excluded | merged | testing/record-only-the-coverage-actually-run | |
| R changelogs; changelog README | split | docs/changelog-entry-ships-with-the-change, docs/dev-log-only-what-changes-a-later-decision, docs/one-changelog-per-audience | the last split out in review |
| changelog README, related histories | merged | docs/one-home-per-kind-of-information | |
| R chat-prompts-when-ask-unavailable | new | tooling/ask-in-chat-when-the-question-tool-is-missing | |
| R code-review; review-code command | merged | review/findings-first-by-severity | |
| R copy-centralization | split | code/centralize-shared-copy-not-every-label, code/no-translation-catalog-before-a-second-language | split in review |
| R design-system, before changing UI | merged | web/design-tokens-not-literals | |
| R design-system, after a visible change | split | testing/prove-ui-changes-with-screenshots, web/critique-the-design-of-a-visible-change | critique pass split out in review |
| R design-system, reference app | merged | sourcing/check-outside-facts-in-their-source | |
| R design-system, traps and catalog lockstep | skipped | | this design system's specifics |
| R e2e-sweep-discipline, one at a time | merged | testing/concurrent-runs-share-no-writable-state | |
| R e2e-sweep-discipline, confirm a red | new | testing/confirm-a-red-before-blaming-the-code | |
| R e2e-sweep-discipline, no timeout or retry | merged | testing/never-weaken-a-check-to-make-it-pass | |
| R e2e-sweep-discipline, owned fixtures | merged | testing/tests-on-shared-data-clean-up-after-themselves | |
| R e2e-sweep-discipline, gate promotion | skipped | | project test-gate policy |
| R list-column-editability | new | workflow/ask-when-a-request-leaves-a-product-choice-open | level 3 |
| R manual-testing-docs; R manual-testing-timestamps | merged | testing/keep-manual-scenarios-mapped-to-code, docs/code-change-updates-its-docs-in-the-same-change, testing/record-only-the-coverage-actually-run, testing/manual-checklists-are-a-regression-suite | the last split out in review |
| R markdown-tables, format only edited paths; R project-overview, Prettier | new | tooling/format-only-the-paths-you-edited | |
| Ledger, markdown hook gap | merged | tooling/one-definition-of-what-gets-checked | |
| R markdown-tables, hand alignment and mega cells | skipped | | formatter plugin detail |
| R methodology-agnostic-product, four contenders | new | workflow/weigh-build-refuse-wait-and-reuse-equally | |
| R methodology-agnostic-product, framing and personas | skipped | | this product's identity |
| R no-cursor-canvas-without-permission | skipped | | one tool's surface preference |
| R no-deprecated-apis; R react-19-event-types | new | code/no-new-uses-of-deprecated-apis | the second is its example |
| R offer-browser-review | new | testing/offer-a-signed-in-view-of-the-change | |
| R openspec-generated-files; openspec/config.yaml | merged | meta/planning-tool-config-carries-artifact-rules | |
| R openspec-ui-scratchpad-mockups; scratchpad-mockups skill | new | web/ui-mockups-as-dated-html-files | procedure |
| R pragmatic-refactoring, DRY default | new | code/extract-on-the-second-copy | |
| R pragmatic-refactoring, drip conversions | new | code/no-drip-conversions | conflicts with rails/partials-declare-their-locals |
| R pragmatic-refactoring, refactor-only changes | new | code/refactors-ship-as-their-own-changes | split from code/no-drip-conversions in review |
| R pragmatic-refactoring, first paragraphs | new | code/extract-when-responsibilities-pile-up | qualifies writing/smallest-diff-no-churn |
| R pragmatic-refactoring, feature folders | skipped | | project layout |
| R pr-creation-gate | new | tooling/open-pull-requests-through-the-gate-script | |
| R production-cloud-promotion; production skill, phase 2 | new | database/classify-each-migration-before-promoting | |
| production skill, phases 1 and 4; backup command | new | safety/verify-the-backup-on-disk-before-a-production-change | |
| R production-cloud-promotion, CI clause | new | safety/promote-only-a-tip-ci-passed | |
| production skill, advisors; Ledger, public-table-grant-shapes | new | tooling/gate-on-an-allowlist-of-expected-findings | guard |
| R project-overview, Playwright MCP sandbox | merged | testing/environment-failure-is-not-a-product-failure | |
| Ledger, CLI upgrade version split | merged | tooling/one-runtime-version-everywhere | |
| R sql-expert-review, predicate drift | new | database/find-every-function-that-checks-a-rule | |
| R sql-expert-review, planner-only predicates | new | testing/guard-non-behavioral-code-structurally | |
| R sql-expert-review, DDL | new | postgres/one-lock-target-per-migration-file | `stack: postgres` |
| R sql-expert-review, references, pgls, mega-RPC helpers | skipped | | tool and project detail |
| R supabase-patterns, search_path | new | postgres/set-function-options-in-the-definition | `stack: postgres` |
| R supabase-patterns, API import boundary | merged | tooling/encode-a-house-convention-as-a-lint-rule | |
| R supabase-patterns, rest | skipped | | Supabase specifics |
| migration skill, immutable; Ledger immutability scope | new | database/migrations-harden-when-another-database-runs-them | |
| Ledger, migration comments | new | database/migration-comments-state-the-decision | |
| R stable-api-surface-inventory | merged | docs/code-change-updates-its-docs-in-the-same-change | |
| R terminal-output-preference | new | tooling/tee-dont-hide-command-output | |
| R terminal-output-preference, long jobs | new | tooling/detach-multi-hour-jobs-from-the-agent-shell | |
| Ledger, foreground for DB work | merged | testing/record-only-the-coverage-actually-run | |
| R terminal-output-preference-details, wait floors | skipped | | one tool's shell settings |
| R test-behavior-changes (+ details) | merged | testing/new-logic-ships-with-its-test | |
| R testing-patterns, jsdom vs browser | new | testing/test-at-the-layer-that-can-see-the-behavior | |
| R testing-patterns, fresh mock objects | new | testing/mocks-return-a-fresh-object-per-call | |
| R testing-patterns, parallel e2e | merged | testing/concurrent-runs-share-no-writable-state | |
| R testing-patterns, harness import order, EACCES | skipped | | project and tool detail |
| R ui-removal-consent (+ details) | new | workflow/removing-a-user-facing-control-needs-a-yes | narrower than workflow/preserve-behavior-unless-authorized |
| R us-english-spelling, spelling | merged | writing/one-spelling-variety-in-new-text | |
| R us-english-spelling, ASCII punctuation | new | writing/ascii-only | `personal` |
| R use-openspec-for-significant-work (+ details) | split | workflow/design-docs-only-for-open-questions, workflow/use-openspec-for-significant-work | threshold merged into the first; the tool choice, setup check, scaffolding by CLI and propose-only went to the second (added later, see below) |
| R use-system-date | new | writing/use-todays-date-from-the-system | |
| R verify-before-building | split | workflow/check-the-existing-tool-before-building-a-new-check, sourcing/reproduce-a-mechanism-before-asserting-it, workflow/no-unrequested-hardening | three imperatives, three decisions |
| ccm command | merged | git/read-the-diff-before-describing-it | |
| AGENTS.md, settled architectural questions | merged | docs/keep-a-dated-decision-log | |
| AGENTS.md, leave local Supabase running | merged | workflow/leave-the-dev-server-running | |
| AGENTS.md, write migration files instead of the CLI command | skipped | | tool quirk |
| AGENTS.md, read the spec before implementing | skipped | | project workflow |
| review-clients skill and command | skipped | | project procedure |
| app/.husky/pre-push, range logic | skipped | | project hook detail |
| OpenSpec generated skills and commands | skipped | | vendored |
| .tools/flutter Gemini files | skipped | | another project's rules |

### Second pass: enforcement and testing guide

| source | disposition | atom | note |
|---|---|---|---|
| check-security-definer-hygiene, check-task-visibility, check-new-table-grants; ADR-0013 | new | tooling/forward-only-gate-from-a-watermark | guard |
| verify-list-column-catalog, verify-filter-rrule-lockstep, verify-design-system-components-catalog | new | testing/drift-checks-read-both-sides | guard |
| app/eslint-semantic-classes.mjs; verify-semantic-class-whitelist; ADR-0037 | new | tooling/derive-the-allowlist-from-the-artifact | guard |
| verify-css-custom-properties | new | web/undefined-css-variables-fail-the-check | guard |
| verify-manual-coverage-docs | new | tooling/start-a-new-check-report-only | |
| dump-current-schema.sh; supabase-patterns, copy live bodies | new | database/commit-a-stamped-schema-snapshot | pattern |
| TESTING.md, Explicitly do NOT automate | merged | docs/keep-a-not-doing-list | a Variant; first an atom of its own, list-what-you-chose-not-to-automate, merged 2026-12-21; refuses pixel diffing, unlike visual-regression projects |
| TESTING.md, Flakiness guardrails, bullets 2-4 | new | testing/wait-on-state-and-freeze-the-clock | |
| escape annotations in the gate scripts | merged | code/every-exception-carries-its-reason | |
| check-task-visibility known gap; selftest modes | merged | meta/a-guard-has-tests-and-listed-limits | |
| eslint.config.js, no-restricted-syntax | merged | tooling/encode-a-house-convention-as-a-lint-rule | |
| ADR-0053 | merged | code/refactors-ship-as-their-own-changes | small extractions ride along; moved here when split in review |
| ADR-0063 | merged | workflow/removing-a-user-facing-control-needs-a-yes, workflow/ask-when-a-request-leaves-a-product-choice-open | source only |
| ADR-0044 | merged | database/migrations-harden-when-another-database-runs-them | source only |
| ADR-0049 | merged | testing/mocks-return-a-fresh-object-per-call | source only |
| TESTING.md, Gate layers; Integration-gate subset | merged | testing/three-tiers-of-checks | |
| TESTING.md, Flakiness, first bullet | merged | testing/tests-on-shared-data-clean-up-after-themselves | |
| verify-prod-advisors.sh header | merged | tooling/gate-on-an-allowlist-of-expected-findings | |
| manual-test-status.mjs header | merged | testing/keep-manual-scenarios-mapped-to-code | mtime caveat |
| check-p0-hygiene.sh | skipped | | a wrapper around two checks already covered |
| verify-pwa-icons | skipped | | project asset check |
| ADR-0049, colocated contract tests per API wrapper | skipped | | project test layout |
| TESTING.md, house patterns (fireEvent, accessible queries) | skipped | | project test style |
| TESTING.md, integration-gate spec list | skipped | | project facts |
| ci.yml job list | skipped | | each step maps to a gate already covered |
| eslint.config.js, Tailwind function helpers | skipped | | tool configuration |

### Later: adopting OpenSpec

Added 2026-12-21 at the same commit. Nothing in the library said to adopt OpenSpec, though three atoms
assumed it, so the tool choice got its own `personal` atom, separate from the universal threshold.

| source | disposition | atom | note |
|---|---|---|---|
| R use-openspec-for-significant-work (+ details), tool choice and flow | new | workflow/use-openspec-for-significant-work | `personal`; requires workflow/design-docs-only-for-open-questions |
| ADR-0006, Decision and Consequences | merged | workflow/use-openspec-for-significant-work | specs committed with the code; workflow is advisory |
| agent-vm/lima.yaml, OpenSpec CLI step | merged | workflow/use-openspec-for-significant-work | the real package is `@fission-ai/openspec`; the bare name is a placeholder |
| ADR-0006, spec tree split at ~200 changes | skipped | | one project's experience of scale, not a rule |

### Third pass: hooks

Added 2026-12-22 at the same commit, when the skills, commands and hooks of the three earlier sources were
checked again. `.cursor/hooks.json` and the script it runs, `.cursor/hooks/check-web-dev-on-stop.sh`, were read
whole. They had been missed; the skills and commands had not.

| source | disposition | atom | note |
|---|---|---|---|
| .cursor/hooks.json; check-web-dev-on-stop.sh | new | tooling/stop-hook-checks-the-running-app | guard; introduced 2026-07-18 |

## Candidates, fourth pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/design-system/accessibility.md, Modals and dialogs (2.4.3) | new | web/dialogs-hold-the-focus-and-give-it-back |  |
| docs/security-input-xss.md, Default web client: XSS-safe rendering | new | web/never-put-untrusted-text-into-html | also from davidshq/chatgpt-better, davidshq/obsidian-plugins-advanced |
| docs/security-input-xss.md, Default web client: XSS-safe rendering, items 5 and 6 | new | web/outside-links-and-images-do-not-leak-the-page |  |
| docs/design-system/accessibility.md, Color and non-text cues; Forms and labels | new | web/status-is-never-shown-by-color-alone |  |
| docs/security-input-xss.md, Summary; Allowed task Markdown (description + comment body) | new | web/store-formatted-text-as-source-not-html |  |
| docs/design-system/accessibility.md, Document defaults | new | web/the-page-title-names-the-view |  |
| docs/security-input-xss.md, Default web client: XSS-safe rendering, item 4 | merged | web/check-a-links-protocol-before-rendering-it |  |
| docs/design-system/accessibility.md, Color and non-text cues; Focus visible; Verification checklist | merged | web/new-ui-meets-wcag-aa |  |
| docs/design-system/accessibility.md, Motion (2.3.3) | merged | web/respect-reduced-motion |  |
| docs/design-system, colors, components, spacing, responsive layout | skipped | | values and components of one product |

## Candidates, command pass

Where this table and an earlier one disagree about a passage, this one holds. `.cursor/skills/supabase-migration/SKILL.md` was read whole this time.

| source | disposition | atom | note |
|---|---|---|---|
| .cursor/skills/extensions/SKILL.md, The two rules everything else follows; Putting extension items into a core surface; docs/adr/0030-extensions-capability-gate.md, Decision; Absence from the catalog is what makes something core | new | code/the-core-does-not-know-its-extensions |  |
| .cursor/skills/supabase-migration/SKILL.md, 2. Write SQL in `supabase/migrations/`, "Every new `public` table"; SECURITY DEFINER RPCs, RPC checklist | new | postgres/grant-access-in-the-migration-itself |  |
| .cursor/skills/production-cloud-promotion/SKILL.md, Phase 1 to Phase 4; Final checklist; .cursor/commands/backup.md, whole command | new | database/promote-a-schema-change-to-production |  |
| .cursor/rules/sql-expert-review.mdc, pgls, "A predicate that exists to reach a PARTIAL index must be inline in the query" | new | postgres/repeat-a-partial-indexs-condition-in-the-query |  |
| .cursor/skills/supabase-migration/SKILL.md, Migration Workflow; Migration Checklist | new | database/write-and-check-a-migration | also from davidshq/mac |
| .cursor/commands/ccm.md, whole command | new | git/draft-a-commit-message-from-the-staged-changes | also from davidshq/obsidian-plugins-advanced |
| .cursor/skills/production-cloud-promotion/SKILL.md, Auth URL changes on linked projects | new | safety/change-one-production-setting-not-the-whole-config |  |
| .cursor/rules/manual-testing-timestamps.mdc, whole rule | new | testing/run-the-manual-scenarios-that-are-due | also from o19s/quepid |
| .cursor/rules/design-system.mdc, Traps lint does not catch, "hover-hidden actions stay visible" | new | web/actions-shown-on-hover-stay-visible-on-touch |  |
| .cursor/rules/design-system.mdc, Traps lint does not catch, "user-resized panes reflow" | new | web/panes-respond-to-their-own-width |  |
| .cursor/commands/review-code.md, whole command | merged | review/findings-first-by-severity | it cited the command already |
| supabase-migration skill, policy templates, RLS helpers, DRY helper table, CLI version notes | skipped |  | helpers and versions of one project |
| review-clients skill and command | skipped |  | one project's start scripts; the general part is in testing/offer-a-signed-in-view-of-the-change |
| scratchpad-mockups skill | skipped |  | already a procedure: web/ui-mockups-as-dated-html-files |
| R methodology-agnostic-product; R react-19-event-types; R project-overview | skipped |  | one product's identity, one library's renamed types, facts about one environment |

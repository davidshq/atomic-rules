# Source report: davidshq/forgetfulme

- repo: https://github.com/davidshq/forgetfulme
- commit read: `bc910a87bf96c510e4b348079b3e776cba57f7a5` (2026-06-28)
- license: none found. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- result: 7 atoms new or first attested here, 7 existing atoms gained a source, 5 passages skipped.
- second pass (2026-12-23, same commit), of the guides written for people: 7 atoms new or first attested here,
  3 existing atoms gained a source, 3 passages skipped.
- command pass (2026-12-23, same commit), a second reading of the commands, skills and rules: 2 atoms new or
  first attested here, 0 existing atoms gained or kept a source, 1 row skipped.

## Origin

The review-code command is in the owner's voice and is `origin: user`; the rest is `unknown`.

## Files read

- .cursorrules
- .cursor/rules/*.mdc (3 files)
- .cursor/commands/*.md (3 files)
- .github/copilot-instructions.md
- docs/architecture/CHROME_EXTENSION_TESTING_BEST_PRACTICES.md, SUPABASE_BEST_PRACTICES.md: second
  pass. Both were read with changes that were not committed yet. The Supabase guide had been
  rewritten, so the headings cited from it are not in the commit named above.

## Files not read, and why

- The other documents under `docs/`: product material.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| .github/copilot-instructions.md, Error Handling - Consistent Approach; Important Gotchas, item 5 | new | code/users-see-a-plain-message-not-the-raw-error |  |
| .cursor/commands/review-code.md, "Are there any TODOs" | new | docs/keep-needed-work-apart-from-ideas | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| .github/copilot-instructions.md, Common Development Patterns | new | meta/recipes-for-changes-that-cross-layers | also from davidshq/QB64Fresh |
| .cursor/commands/pragverify.md, opening paragraph; Anti-patterns, last bullet | new | review/a-review-request-means-report-and-stop | also from Eccentric-Quality-Solutions/interactive-review, davidshq/QB64Fresh |
| .cursor/commands/pragverify.md, Process, steps 1 and 2 | new | review/verify-a-finding-before-reporting-or-fixing-it | also from Eccentric-Quality-Solutions/interactive-review, Eccentric-Quality-Solutions/udm-vpn-monitor |
| .github/copilot-instructions.md, Important Gotchas, item 1; Project Overview, Key Constraint | new | web/extension-workers-keep-no-state-in-memory |  |
| .cursor/rules/markdown-tables.mdc, whole rule | new | writing/short-separator-rows-in-markdown-tables |  |
| .cursor/rules/prettier-eslint.mdc, opening paragraph | merged | code/style-from-config-then-guidelines-then-code |  |
| .cursor/commands/pragverify.md, Decision framework; Output format | merged | review/rate-each-item-for-priority |  |
| .cursor/commands/review-code.md, whole command | merged | review/review-the-sessions-own-changes |  |
| .cursor/rules/playwright-e2e.mdc, Fail fast; When tests fail | merged | testing/fix-failing-tests-one-at-a-time |  |
| .cursor/rules/playwright-e2e.mdc, Speed | merged | testing/wait-on-state-and-freeze-the-clock |  |
| .cursor/rules/prettier-eslint.mdc, After editing | merged | tooling/format-only-the-paths-you-edited |  |
| .cursor/rules/playwright-e2e.mdc, Run commands (never hide output) | merged | tooling/tee-dont-hide-command-output |  |
| playwright-e2e.mdc, mock requirements and worker count | skipped | | facts about this test setup |
| prettier-eslint.mdc, the style settings | skipped | | they restate the config files |
| copilot-instructions, architecture, services, record format, message passing | skipped | | facts about one codebase |
| review-for-tests.md | skipped | | generic prompt |
| .cursorrules, first line | skipped | | a reminder of the platform |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/architecture/SUPABASE_BEST_PRACTICES.md, Row Level Security (RLS), Notes | new | postgres/an-update-policy-needs-a-select-policy |  |
| docs/architecture/SUPABASE_BEST_PRACTICES.md, Row Level Security (RLS), Notes | new | supabase/never-authorize-from-data-the-user-can-edit |  |
| docs/architecture/SUPABASE_BEST_PRACTICES.md, Efficient Queries | new | database/page-long-lists-with-a-cursor |  |
| docs/architecture/SUPABASE_BEST_PRACTICES.md, API Keys - Publishable vs Secret | new | supabase/the-service-key-never-reaches-a-client |  |
| docs/architecture/CHROME_EXTENSION_TESTING_BEST_PRACTICES.md, Chrome API Mocking | new | testing/mock-the-host-api-in-one-setup-file | also from davidshq/chatgpt-better |
| docs/architecture/SUPABASE_BEST_PRACTICES.md, Session Lifecycle | new | supabase/ask-the-server-who-the-user-is-before-sensitive-work |  |
| docs/architecture/CHROME_EXTENSION_TESTING_BEST_PRACTICES.md, Critical Issue: Directory Naming Restrictions | new | web/no-underscore-folders-in-an-extension |  |
| docs/architecture/SUPABASE_BEST_PRACTICES.md, Row Level Security (RLS), Notes, first and third bullets | merged | supabase/fast-row-level-security-policies |  |
| docs/architecture/SUPABASE_BEST_PRACTICES.md, Efficient Queries, "sanitize user input first" | merged | supabase/quote-values-in-postgrest-filters |  |
| docs/architecture/SUPABASE_BEST_PRACTICES.md, Row Level Security (RLS) | merged | supabase/row-level-security-on-every-exposed-table |  |
| SUPABASE_BEST_PRACTICES.md, migrations workflow | skipped | | covered by the migration atoms in `database` |
| SUPABASE_BEST_PRACTICES.md, error categories, offline queue, implementation options | skipped | | design of one product |
| CHROME_EXTENSION_TESTING_BEST_PRACTICES.md, folder layout, coverage goals | skipped | | project choices |

## Candidates, command pass

Where this table and an earlier one disagree about a passage, this one holds.

| source | disposition | atom | note |
|---|---|---|---|
| .cursor/commands/pragverify.md, whole command | new | review/triage-findings-before-fixing-them |  |
| .cursor/commands/review-for-tests.md, whole command | new | testing/review-the-tests-you-changed | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| review-code command | skipped |  | covered by the review atoms, which already cite it |

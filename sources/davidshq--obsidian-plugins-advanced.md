# Source report: davidshq/obsidian-plugins-advanced

- repo: https://github.com/davidshq/obsidian-plugins-advanced
- commit read: `78d2cd7abfd1600e686cfd883aea80f12ab7d8c7` (2026-02-03)
- license: none found. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- result: 0 atoms new or first attested here, 5 existing atoms gained a source, 2 passages skipped.
- second pass (2026-12-23, same commit), of the guides written for people: 4 atoms new or first attested here,
  0 existing atoms gained a source, 2 passages skipped.
- third pass (2026-12-23, same commit), of guides and decision records: 7 atoms new or first attested here,
  3 existing atoms gained a source, 2 rows skipped.
- command pass (2026-12-23, same commit), a second reading of the commands, skills and rules: 2 atoms new or
  first attested here, 0 existing atoms gained or kept a source, 1 row skipped.

## Origin

The two commands are in the owner's voice and are `origin: user`; the rest is `unknown`.

## Files read

- .cursorrules
- .cursor/commands/commit-message.md, review-code.md
- docs/DEVELOPMENT.md: second pass
- docs/css-styling-best-practices.md: second pass
- docs/e2e-testing-electron-apps.md: second pass
- docs/adr/ (all 7 decision records): third pass
- docs/plugin-development.md: third pass
- tests/README.md: third pass

## Files not read, and why

- `docs/css-variables.md`, `docs/data-structure.md`: reference pages, only the openings were read. `FUTURE.md`,
  `TODO.md`: ideas and work lists.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| .cursorrules, sixth bullet | merged | code/no-new-uses-of-deprecated-apis |  |
| .cursorrules, fourth and fifth bullets | merged | docs/keep-a-lessons-file |  |
| .cursor/commands/commit-message.md, first line | merged | git/commit-only-on-an-explicit-request |  |
| .cursor/commands/review-code.md, whole command | merged | review/review-the-sessions-own-changes |  |
| .cursorrules, first bullet | merged | writing/use-todays-date-from-the-system |  |
| .cursorrules, keep dependencies current; follow best practices | skipped | | too general to act on |
| .cursorrules, lint, format, add tests on critical paths | skipped | | covered by existing atoms |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/DEVELOPMENT.md, Event Registration Best Practices; Interval Registration | new | code/release-what-you-register |  |
| docs/DEVELOPMENT.md, AbortController for Async Cancellation | new | web/cancel-the-request-that-was-overtaken |  |
| docs/DEVELOPMENT.md, XSS Prevention | new | web/never-put-untrusted-text-into-html | also from davidshq/chatgpt-better, davidshq/tasks-api |
| docs/css-styling-best-practices.md, Core Principles; Naming Conventions | new | web/plugins-use-the-hosts-style-variables |  |
| docs/DEVELOPMENT.md, setup, manifest, build configuration, settings tab | skipped | | facts about one platform |
| docs/e2e-testing-electron-apps.md | skipped | | tool reference |

## Candidates, third pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/adr/0002-caching-strategy.md, ETag Implementation | new | code/ask-whether-it-changed-before-downloading |  |
| docs/adr/0007-error-handling-and-rate-limiting.md, Error Caching | skipped |  | atom deleted in review by the owner, 2026-12-23 |
| docs/adr/0007-error-handling-and-rate-limiting.md, User Feedback | new | code/report-a-repeated-problem-once | also from davidshq/mac-store-crawler |
| docs/adr/0007-error-handling-and-rate-limiting.md, Graceful Degradation; docs/adr/0002-caching-strategy.md, Decision | new | code/serve-the-last-good-copy-and-say-so |  |
| docs/adr/0004-testing-strategy.md, Mocking Strategy | new | testing/mock-only-the-part-you-replace |  |
| docs/adr/0005-accessibility-implementation.md, Semantic HTML | new | web/native-elements-before-aria | also from davidshq/mac |
| docs/adr/0005-accessibility-implementation.md, Screen Reader Support | new | web/status-messages-are-announced | also from davidshq/mac |
| docs/adr/0006-configuration-management.md, Decision | merged | code/read-settings-through-one-module |  |
| docs/adr/0007-error-handling-and-rate-limiting.md, Retry Logic | merged | code/retries-are-bounded-and-only-for-transient-errors |  |
| docs/adr/0005-accessibility-implementation.md, Keyboard Navigation; Focus Indicators | merged | web/new-ui-meets-wcag-aa |  |
| docs/adr, 0001 and 0003, services and views | skipped |  | architecture of one plugin |
| docs/plugin-development.md; tests/README.md | skipped |  | facts about one platform; how to run the tests |

## Candidates, command pass

Where this table and an earlier one disagree about a passage, this one holds.

| source | disposition | atom | note |
|---|---|---|---|
| .cursor/commands/commit-message.md, first line | new | git/draft-a-commit-message-from-the-staged-changes | also from davidshq/tasks-api |
| .cursor/commands/commit-message.md, second line | new | git/prepare-the-staged-changes-for-a-commit | also from Eccentric-Quality-Solutions/udm-vpn-monitor, o19s/hello-ltr |
| review-code command | skipped |  | covered by the review atoms, which already cite it |

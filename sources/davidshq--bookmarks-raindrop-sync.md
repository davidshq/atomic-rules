# Source report: davidshq/bookmarks-raindrop-sync

- repo: https://github.com/davidshq/bookmarks-raindrop-sync
- commit read: `620a3829816c739ee1cb877a509c364777e88df7` (2026-12-21)
- license: none found. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- result: 4 atoms new or first attested here, 1 existing atoms gained a source, 0 passages skipped.
- second pass (2026-12-23, same commit), of the guides written for people: 3 atoms new or first attested here,
  1 existing atom gained a source, 2 passages skipped.

## Origin

The rules answer a dated incident. Nobody is recorded as their author, so they are `origin:
unknown`. The incident is retold without account details.

## Files read

- AGENTS.md
- docs/sync-engine.md (Deletes need evidence)
- scripts/lib/token.mjs (exports)
- docs/raindrop-api-best-practices.md: second pass

## Files not read, and why

- OpenSpec skills and commands, where present: vendored (`author: openspec`, `generatedBy`), not
  read.
- `.claude/settings.local.json`: one person's local permission list.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| AGENTS.md, Never treat an Edge bookmark id as durable identity, second paragraph; docs/sync-engine.md, Deletes need evidence; Delete circuit breaker | new | code/a-missing-record-is-not-a-delete | also from Eccentric-Quality-Solutions/interactive-review |
| AGENTS.md, Never treat an Edge bookmark id as durable identity | new | code/outside-ids-are-a-cache-not-an-identity |  |
| AGENTS.md, Never edit the browser's Bookmarks file on disk | new | code/use-the-api-not-another-programs-data-files |  |
| AGENTS.md, Live Raindrop tests use the test account only; scripts/lib/token.mjs, assertTestAccount | new | safety/live-tests-use-only-the-test-account |  |
| AGENTS.md, Before any destructive sync change | merged | safety/verify-the-backup-on-disk-before-a-production-change |  |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/raindrop-api-best-practices.md, Listing and pagination, Search caveats | new | code/check-fuzzy-search-results-for-an-exact-match |  |
| docs/raindrop-api-best-practices.md, Be gentle (terms + rate limit); Retry, queue, and UX | new | code/one-rate-budget-for-all-callers |  |
| docs/raindrop-api-best-practices.md, Edge-owned writes only (field-selective) | new | code/send-only-the-fields-you-own |  |
| docs/raindrop-api-best-practices.md, Deletes and Trash, practice 2 | merged | code/a-missing-record-is-not-a-delete |  |
| raindrop-api-best-practices.md, collection ids, page size, export and trash endpoints | skipped | | facts about one API |
| raindrop-api-best-practices.md, retry and dead letters | skipped | | covered by code/retries-are-bounded-and-only-for-transient-errors |

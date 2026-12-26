# Source report: davidshq/chatgpt-better

- repo: https://github.com/davidshq/chatgpt-better (private)
- commit read: `a4327bf3a35e77129749ce55424534752d161159` (2026-03-27)
- license: none found. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- result: 1 atoms new or first attested here, 2 existing atoms gained a source, 3 passages skipped.
- second pass (2026-12-23, same commit), of the guides written for people: 3 atoms new or first attested here,
  0 existing atoms gained a source, 3 passages skipped.

## Origin

The text is in the owner's own voice, so it is `origin: user`.

## Files read

- .cursorrules
- WEB_EXTENSION_BEST_PRACTICES.md: second pass
- TESTING_BEST_PRACTICES.md: second pass

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| .cursorrules, "If tests involve hitting an actual website" | new | testing/no-snapshots-of-live-responses | first filed as an atom of its own, merged 2026-12-26 |
| .cursorrules, last bullet | merged | review/review-the-sessions-own-changes |  |
| .cursorrules, first bullet | merged | writing/use-todays-date-from-the-system |  |
| .cursorrules, follow the guides, write JSDoc | skipped | | pointers and general advice |
| .cursorrules, choice of test runners | skipped | | project stack |
| .cursorrules, run tests after significant changes | skipped | | covered by testing/three-tiers-of-checks |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| TESTING_BEST_PRACTICES.md, Key Setup File Requirements; Pitfall 3: State Pollution Between Tests | new | testing/mock-the-host-api-in-one-setup-file | also from davidshq/forgetfulme |
| WEB_EXTENSION_BEST_PRACTICES.md, Permissions; Web Accessible Resources | new | web/extension-least-privilege |  |
| WEB_EXTENSION_BEST_PRACTICES.md, Code Security | new | web/prevent-xss | also from davidshq/obsidian-plugins-advanced, davidshq/tasks-api |
| WEB_EXTENSION_BEST_PRACTICES.md, performance, cross-browser, store listing, updates | skipped | | general advice, or facts about one platform |
| WEB_EXTENSION_BEST_PRACTICES.md, Service Workers | skipped | | covered by web/extension-workers-keep-no-state-in-memory |
| TESTING_BEST_PRACTICES.md, dependency injection, runner configuration, CI examples | skipped | | examples for one test runner |

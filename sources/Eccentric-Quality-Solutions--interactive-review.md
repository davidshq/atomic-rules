# Source report: Eccentric-Quality-Solutions/interactive-review

- repo: https://github.com/Eccentric-Quality-Solutions/interactive-review
- commit read: `e9f366cf725dc456b3dfd9ab90ba407aa9f17b1b` (2026-09-29)
- license: MIT. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- result: 18 atoms new or first attested here, 15 existing atoms gained a source, 5 passages skipped.
- second pass (2026-12-23, same commit), of the guides written for people: 2 atoms new or first attested here,
  0 existing atoms gained a source, 1 passage skipped.

## Origin

The rules speak of the owner by name and record the owner's decisions, but nothing says who worded
each one, so they are `origin: unknown`. Dates are those of the commits that added the passages.

## Files read

- CLAUDE.md
- openspec/config.yaml
- docs/test-strategy.md (the rules, diagnosis, lessons, waiting, not building)
- scripts/mutation-check.mjs (header and main loop)
- .github/workflows/ci.yml
- docs/review-ui-legibility.md: second pass

## Files not read, and why

- OpenSpec skills and commands, where present: vendored (`author: openspec`, `generatedBy`), not
  read.
- The other documents under `docs/` and the source code: product material.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| docs/test-strategy.md, The rules, rule 2; Lessons from the defects, "Fixes regress too"; CLAUDE.md, Writing in the repo, last bullet | new | code/a-comment-that-claims-an-invariant-names-its-test |  |
| docs/test-strategy.md, Lessons from the defects, "A missing record must read as the safe value" | new | code/a-missing-record-is-not-a-delete | also from davidshq/bookmarks-raindrop-sync |
| CLAUDE.md, Building, "Build the smallest thing that meets the ask" | new | code/build-the-smallest-thing-that-meets-the-request | also from Eccentric-Quality-Solutions/udm-vpn-monitor, davidshq/QB64Fresh, davidshq/chronicle |
| docs/test-strategy.md, Lessons from the defects, "A failure must reach the caller" | new | code/no-success-message-after-a-failure | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| CLAUDE.md, Building, last bullet | new | meta/state-each-rule-once | folded in from a-new-rule-replaces-or-tightens-an-old-one 2026-12-23 |
| CLAUDE.md, Scope, first bullet | new | review/a-review-request-means-report-and-stop | also from davidshq/QB64Fresh, davidshq/forgetfulme |
| CLAUDE.md, Building, "Review findings are hypotheses, not facts" | new | review/verify-a-finding-before-reporting-or-fixing-it | also from Eccentric-Quality-Solutions/udm-vpn-monitor, davidshq/forgetfulme |
| CLAUDE.md, Verification, "A fix lands with a test that fails on the code before it"; docs/test-strategy.md, The diagnosis; The rules, rule 1; openspec/config.yaml, rules.tasks, first item | new | testing/a-fix-lands-with-a-test-that-fails-without-it |  |
| docs/test-strategy.md, Waiting in integration tests, second and third bullets | new | testing/prove-idle-before-asserting-nothing-happened |  |
| scripts/mutation-check.mjs, header comment; .github/workflows/ci.yml, unit job, "Mutation check" | new | testing/reintroduce-each-fixed-bug-in-ci |  |
| docs/test-strategy.md, The rules, "Build stamp"; CLAUDE.md, Verification, last bullet | new | tooling/stamp-each-build |  |
| CLAUDE.md, Verification, "When <user> reports extension behaviour..."; CLAUDE.md, Verification, "After a source change, rebuild and reinstall" | new | workflow/check-which-build-is-running-before-diagnosing | also from davidshq/QB64Fresh |
| CLAUDE.md, Scope, last bullet | new | workflow/files-may-change-while-you-work |  |
| CLAUDE.md, Building, "Before a source change, list what it touches and check each" | new | workflow/list-what-a-change-touches-first |  |
| openspec/config.yaml, rules.proposal, first item; CLAUDE.md, Building, first bullet | new | workflow/proposals-state-their-non-goals |  |
| CLAUDE.md, Verification, last bullet | new | workflow/suggest-a-version-bump-but-ask | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| CLAUDE.md, Building, "At most two review-and-fix rounds per change"; docs/test-strategy.md, Lessons from the defects, "Fixes regress too" | new | workflow/two-fix-rounds-then-rethink |  |
| CLAUDE.md, Building, first bullet; openspec/config.yaml, rules.specs | new | workflow/update-the-plan-when-the-request-changes |  |
| docs/test-strategy.md, Deliberately not building | merged | docs/keep-a-not-doing-list |  |
| CLAUDE.md, Writing in the repo, "todo.md holds open items only" | merged | docs/todo-files-hold-only-open-work |  |
| CLAUDE.md, Scope, "Never commit, push, stage, branch, stash or open PRs" | merged | git/commit-only-on-an-explicit-request |  |
| CLAUDE.md, Scope, "Never commit, push, stage, branch, stash or open PRs" | merged | git/user-owns-the-index |  |
| openspec/config.yaml, rules | merged | meta/planning-tool-config-carries-artifact-rules |  |
| CLAUDE.md, Writing in the repo, first bullet | merged | meta/rules-live-in-the-repo-not-agent-memory |  |
| CLAUDE.md, Scope, "A short approval covers only the named items" | merged | safety/a-yes-covers-one-action |  |
| CLAUDE.md, Writing in the repo, "Do not paste subagent or persona output into the repo as fact" | merged | sourcing/agent-text-is-not-a-user-ruling |  |
| CLAUDE.md, Verification, "A user-visible feature is done only after it has been used end to end" | merged | testing/checks-perform-the-key-action |  |
| docs/test-strategy.md, The integration suite on this machine | merged | testing/confirm-a-red-before-blaming-the-code |  |
| docs/test-strategy.md, The rules, rule 3 | merged | testing/property-tests-for-crisp-invariants |  |
| docs/test-strategy.md, Lessons from the defects, "A test of the watcher must be able to fail without it" | merged | testing/prove-a-new-check-can-fail |  |
| CLAUDE.md, Verification, first two bullets | merged | testing/three-tiers-of-checks |  |
| docs/test-strategy.md, Waiting in integration tests, first bullet | merged | testing/wait-on-state-and-freeze-the-clock |  |
| CLAUDE.md, Building, first bullet | merged | workflow/use-openspec-for-significant-work |  |
| CLAUDE.md, rebuild and reinstall the package after a source change | skipped | | project procedure; the general part is in workflow/check-which-build-is-running-before-diagnosing |
| CLAUDE.md, integration suite at most once per turn and only for two files | skipped | | project test policy; testing/three-tiers-of-checks covers the principle |
| test-strategy, lessons on git path arguments, splices, queue order, rescans | skipped | | facts about this extension |
| test-strategy, no coverage targets, no pixel tests | skipped | | project decisions; used only as an example for docs/keep-a-not-doing-list |
| ci.yml, raised watch limits, deep property sweep with fixed seeds | skipped | | CI detail |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/test-strategy.md, Lessons from the defects | new | code/ask-what-can-run-during-each-await |  |
| docs/test-strategy.md, Lessons from the defects, first bullet | new | git/read-a-file-from-the-index-by-its-exact-path |  |
| docs/review-ui-legibility.md | skipped | | analysis of one interface |

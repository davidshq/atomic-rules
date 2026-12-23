# Source report: davidshq/ruledex-store

- repo: https://github.com/davidshq/ruledex-store (private)
- commit read: `0b354060d794e1c45be274bc266c20db52a3b1f1` (2026-08-18)
- license: none found. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- result: 1 atom new or first attested here, 5 existing atoms gained a source, 2 passages skipped.

## Origin

The hello-ltr files were collected from a checkout that is not on this machine, so they are
cited here by their path in the store. The review and commit commands are in the owner's voice and are
`origin: user`; the rest is `unknown`. The store keeps no license with the collected files, so practices are restated.

## Files read

- hooks/README.md, hooks/pre-push
- osc/hello-ltr/.cursor/commands/*.md (2 files)
- osc/splainer-search/CLAUDE.md

## Files not read, and why

- This repo stores agent files collected from other repos. Copies of files from repos that have
  their own report here were not read again.
- Other folders of the store: out of scope.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| hooks/pre-push, whole file; hooks/README.md, whole file | new | safety/a-pre-push-hook-scans-for-secrets |  |
| osc/hello-ltr/.cursor/commands/prepare-for-commit.md, first bullet | merged | docs/changelog-entry-ships-with-the-change |  |
| osc/hello-ltr/.cursor/commands/review-code-changes.md, "Did you learn any important lessons" | merged | docs/keep-a-lessons-file |  |
| osc/hello-ltr/.cursor/commands/review-code-changes.md, whole command | merged | review/review-the-sessions-own-changes |  |
| hooks/README.md, Verifying it works | merged | testing/prove-a-new-check-can-fail |  |
| osc/hello-ltr/.cursor/commands/prepare-for-commit.md, bullets on the version | merged | workflow/suggest-a-version-bump-but-ask |  |
| osc/hello-ltr/.cursor/commands/prepare-for-commit.md, decision records and commit message | skipped | | covered by docs/keep-a-dated-decision-log and writing/commit-messages-say-what-and-why |
| osc/splainer-search/CLAUDE.md | skipped | | no rule in it |

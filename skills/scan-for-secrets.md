---
number: 246
id: skills/scan-for-secrets
title: Scan the diff and the staged paths for secrets before finishing
kind: skill
summary: Before finishing or committing, grep the working diff and review every staged path for keys and tokens; never stage a secret, even when told to commit all.
scope: universal
applies_to: []
tags: [safety, secrets, git, security]
params:
  secret_pattern: the regex of key prefixes and assignments the project scans for
requires: []
conflicts: []
related:
  - safety/no-secrets-get-committed
  - safety/nothing-private-in-the-repo
  - git/commit-only-on-an-explicit-request
enforced_by: []
status: draft
---

## Steps

1. Before finishing a change, scan everything that is not committed yet: the files on disk
   (`git diff HEAD -U0`), the staged versions (`git diff --cached -U0`), and the whole of each new file
   (`git ls-files --others --exclude-standard` lists them). A secret that was staged and then removed from
   the file on disk shows only in the staged version, and would still be committed.
   Scan with {{secret_pattern}}, for example service keys, private key headers, live API key
   prefixes and `password=` assignments. Match on prefixes; length assertions make the regex slow
   and add little.
   Print only the line numbers of the matches (`| cut -d: -f1`, or `-f1,2` where file names come first),
   so that a secret does not end up in the transcript. If a scanner such as `gitleaks` is installed, run
   it as well, with `--redact`: it knows many more formats than a pattern does.
2. On a commit or pull request request, review the **staged** paths as well, not only the diff you
   wrote: what is about to land includes other sessions' staged work. Refuse `.env` and other local
   config files.
3. Do not stage a secret even when asked to commit everything. Warn, and offer to add the file to
   `.gitignore`.
4. If something is found, stop, tell the user and redact it. If it was already pushed, say that it must
   be rotated.

## Why

Scanning the history (`git log -p --all`) walks every ref and is not a check on what is about to be
committed. The working diff and the staged paths are where a new secret actually is.

## Notes

The source allows the local development anon key, localhost URLs, environment variable names,
placeholders and documented seed users, and lists them so the scan does not cry wolf.

Corrected in review (2026-12-22): the source scans `git diff -U0`, which leaves out staged edits and new
files.

Added in review (2026-12-23), not in the source: hiding the match, and the scanner.

Added in review (2026-12-27), not in the source: the scan of the staged versions.

## Further reading

- [gitleaks](https://github.com/gitleaks/gitleaks): what it scans for, and its `--redact` option.
- [GitHub Docs, removing sensitive
  data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository):
  revoke or rotate a leaked secret first.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/security-checklist.md#L32): "any output means review those files before committing"
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/map-codebase.md#L343), in a step that writes docs:
  "Scan output files for accidentally leaked secrets before committing."
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/verification-loop/SKILL.md#L51) (part): "Print file names and line numbers only, never the matching text"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/document-generate/SKILL.md#L449) (part), in a skill that writes docs:
  "scan the staged doc content and block on a HIGH credential"

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/no-secrets-in-git.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-06-28
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: no-secrets-in-git entry
  origin: unknown
  backed_by: stated
```

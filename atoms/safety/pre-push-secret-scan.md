---
number: 222
id: safety/pre-push-secret-scan
title: A pre-push hook scans for secrets
kind: guard
summary: A versioned pre-push hook scans the commits being pushed for secrets, refuses the push if it finds one, and refuses it too if the scanner is missing.
scope: universal
applies_to: []
tags: [secrets, git, hooks]
params: {}
requires: []
conflicts: []
related:
  - safety/no-secrets-get-committed
  - skills/scan-for-secrets
  - tooling/versioned-pre-commit-hook
  - testing/prove-a-new-check-can-fail
  - meta/guard-messages-say-what-to-do-instead
enforced_by: []
status: draft
---

## Check

A git `pre-push` hook, kept in the repo, runs a secret scanner (`gitleaks`, for example) over the
commits being pushed, and refuses the push if it finds something.

- It scans only the new commits. For a branch that the remote does not have yet, it scans everything
  reachable from it.
- It fails closed: if the scanner is not installed, the push is refused, and the message says how to
  install it.
- To skip it on purpose, set an environment variable for that push; the hook then prints that the scan
  was skipped. `git push --no-verify` skips it too, without a word, so add a scan on the server where
  the host offers one, such as GitHub's push protection.
- The scanner redacts what it finds, so that the secret does not end up in a log as well.
- Setup points `core.hooksPath` at the versioned folder, because git does not turn such hooks on by
  itself.

Test the hook by pushing a throwaway branch to a local bare repo with a made-up token in it.
Scanners ignore the well-known example keys from documentation, so a test with one of those passes
and proves nothing.

## Why

A secret that has reached a remote stays in its history. Deleting the file does not help: the
credential must be replaced and the history rewritten. The push is the last moment when the repair
is cheap. That nothing in the repo is supposed to be a secret is an expectation, not a check.

## Notes

The source chose push over commit because a tool commits there on the user's behalf, and a failing
pre-commit hook would stop that tool halfway with files left staged. Where people make the commits,
a pre-commit scan finds the secret earlier, and the two can be combined.

Corrected in review (2026-12-23): the check called the variable the one way around the hook. Added in
review, not in the source: the scan on the server.

## Further reading

- [git push](https://git-scm.com/docs/git-push): with `--no-verify`, the pre-push hook is bypassed
  completely.
- [GitHub Docs, push
  protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection): blocks a push that
  holds a secret before it reaches the repo.
- [gitleaks](https://github.com/gitleaks/gitleaks): the scanner, and its `--redact` option.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.kiro/docs/security-guide.md#L422) (part): "Update .gitignore and pre-commit hooks"
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/SECURITY.md#L58) (part): "Enabled on the repository, including push protection"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/crew/docs/troubleshooting.md#L2821) (part): "the early secrets scan"
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/leaked-secrets/SKILL.md#L31) (part):
  "Implement git-secrets or a pre-commit hook to prevent future leaks."

## Sources

```yaml
- repo: davidshq/ruledex-store
  commit: 0b354060d794
  path: hooks/pre-push
  locator: whole file
  origin: unknown
  backed_by: stated
  date: 2026-08-09
- repo: davidshq/ruledex-store
  commit: 0b354060d794
  path: hooks/README.md
  locator: whole file
  origin: unknown
  backed_by: stated
  date: 2026-08-09
```

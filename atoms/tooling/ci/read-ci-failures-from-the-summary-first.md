---
number: 382
id: tooling/read-ci-failures-from-the-summary-first
title: Read CI failures from the summary first
kind: procedure
summary: To find why a pull request fails, list its checks, read the posted failure summary, then the report files, and read raw logs only for what is left.
scope: stack
applies_to: [github]
tags: [ci, github, diagnosis]
params: {}
requires: []
conflicts: []
related:
  - testing/read-the-log-never-rerun-to-read
  - testing/confirm-a-red-before-blaming-the-code
enforced_by: []
status: draft
---

## Steps

1. List the pull request's checks and note which failed (`gh pr checks <pull request>`).
2. Look for a comment in which CI has posted a summary of the failed tests, and read that first.
3. For a failed job the summary does not cover, download its test report and read the failures from
   that (`gh run download <run id>`).
4. Read raw logs only for jobs with no report, such as lint and type checks, and only the failed
   steps (`gh run view <run id> --log-failed`).
5. For each failure, check that the test's source is in this repo. Some suites live in another one.

## Why

Full CI logs run to many thousands of lines, nearly all from steps that passed. The summary and the
report files hold the same failures in a few.

## Notes

Which jobs the summary covers differs by project. Write that down beside the procedure.

## Further reading

- [gh run view](https://cli.github.com/manual/gh_run_view): `--log-failed` shows only the failed steps.

## In other rule sets

- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-create-pr/SKILL.md#L101) (part)
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/.agents/skills/release-openspec/SKILL.md#L167) (part)
- [mitsuhiko/agent-stuff](https://github.com/mitsuhiko/agent-stuff/blob/0865c849befd2021490679f96a8dee58c84ac857/skills/github/SKILL.md#L27) (part)

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: CLAUDE.md
  locator: Analyzing CI Failures for a PR
  origin: unknown
  backed_by: stated
```

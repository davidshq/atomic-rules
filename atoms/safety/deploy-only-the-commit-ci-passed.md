---
number: 229
id: safety/deploy-only-the-commit-ci-passed
title: The deploy job builds only the commit CI passed
kind: guard
summary: The deploy workflow starts from a completed CI run, only if it succeeded, checks out that run's commit, and never cancels a deploy in progress.
scope: stack
applies_to: [github-actions]
tags: [ci, deployment, production]
params: {}
requires: []
conflicts: []
related:
  - tooling/health-check-after-a-deploy
enforced_by: []
status: draft
---

## Check

The production deploy workflow is triggered by the completion of the CI workflow on the main branch,
not by the push.

- It runs only when that CI run succeeded and was itself started by a push, not by a pull request.
- It checks out the commit that the CI run tested, not the branch's current tip.
- Deploys queue: a newer one waits for the one in progress and does not cancel it.
- Right before it deploys, it compares its commit with the one that is live, and stops if its own is older.
  CI runs can finish in another order than their commits were pushed. Going back to an older version is a
  separate action that a person starts.
- The deployed release is labeled with the commit's hash.

## Why

Deploying on push races the tests. Even a deploy that waits for CI can ship an untested commit, when
it checks out the branch and someone has pushed in the meantime. Cancelling a deploy halfway can
leave the site between two versions. A CI run for a pull request can come from a fork, and this workflow
holds the deploy secrets, so it must not build that code.

## Variants

On GitHub Actions: a `workflow_run` trigger, a condition that `conclusion` is `success` and `event` is
`push`, a checkout of `github.event.workflow_run.head_sha`, and `cancel-in-progress: false`.

GitHub keeps only one waiting run per concurrency group: a newer one replaces it. That is fine where
each deploy ships the whole app. Set `queue: max` where every run must happen, for example because each
applies its own migration.

## Notes

Added in review (2026-12-23): the condition that a push started the CI run, and the note on
waiting runs.

Added in review (2026-12-27), not in the source: the comparison with the live commit.

## Further reading

- [GitHub Security Lab, preventing pwn
  requests](https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/): why a
  `workflow_run` workflow, which has access to secrets, must not build untrusted code.
- [GitHub Docs, workflow
  concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency):
  what happens to waiting runs, and the `queue` property.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/github-ops/references/ecc-release-checklist.md#L108) (part): "`merge -> exact main CI green -> signed tag push`"

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .github/workflows/deploy.yml
  locator: on, concurrency, if, and the checkout ref
  origin: unknown
  backed_by: stated
```

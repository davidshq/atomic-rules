---
number: 525
id: review/name-what-needs-a-human-eye
title: A review names what a person should look at
kind: rule
summary: After the findings, list what a person should see even if nothing is wrong, such as migrations, dependencies, permissions, breaking changes and deletions.
scope: universal
applies_to: []
tags: [reporting, risks]
params: {}
requires: []
conflicts: []
related:
  - review/findings-first-by-severity
  - review/account-for-every-file
enforced_by: []
status: draft
---

## Rule

At the end of a review, after the findings, list what a person should look at even though you found nothing
wrong with it. Name the file and what changed, for each of these that the change contains:

- a database migration;
- a new dependency, or a changed version or lockfile;
- a change to sign-in, permissions or access rules;
- a change to a public interface, a schema or a file format that breaks its users;
- an operation that deletes data or cannot be undone.

Keep this list apart from the findings. Its items are not defects, do not change the verdict and are not
things to fix. If none applies, leave the list out.

## Why

Some changes are right in the code and still wrong for the project, and only a person knows that: whether a
package is acceptable, or whether a client still uses the old interface. A review that finds no defect
otherwise passes over them in silence.

## Sources

```yaml
- repo: mitsuhiko/agent-stuff
  commit: 0865c849befd
  path: extensions/review.ts
  locator: Required human callouts
  origin: unknown
  backed_by: stated
```

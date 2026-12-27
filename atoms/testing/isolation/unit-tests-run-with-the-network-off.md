---
number: 352
id: testing/unit-tests-run-with-the-network-off
title: Unit tests run with the network off
kind: guard
summary: CI runs the unit suite in a container with no network, so a test that quietly needs a service or the internet fails; tests that need one run in one job.
scope: universal
applies_to: []
tags: [ci, unit-tests, isolation]
params: {}
requires: []
conflicts: []
related:
  - testing/mark-and-skip-tests-that-disturb-the-user
  - testing/screenshot-tests-capture-only-fixture-controlled-content
enforced_by: []
status: draft
---

## Check

- The CI job that runs the fast suite (unit tests, lint, mutation tests) runs it with networking turned
  off, for example `docker run --network none`. Dependencies are installed in an earlier step that may
  use the network.
- The few tests that need a real service (a database, a model server, an outside API) skip themselves
  when it is absent. One job provides the service and runs them.

## Why

A unit test that reaches a database or the internet passes on a developer's machine and fails, or
slows down, wherever that service is missing. Writing "no network" in a guideline does not catch the
test that does it by accident. A job without a network fails it on its first run, and a comment on
the job says what it expects to need and what it does not.

## Seen in practice

The source runs its frontend tests and lint, and its scheduled mutation run, with no network. A comment
records that no database, identity provider, search endpoint or model service is needed. The two
backend tests that call a real model skip elsewhere, and run only in the one job that starts a small
local model server.

## Further reading

- [Docker: none network driver](https://docs.docker.com/engine/network/drivers/none/): inside such a container
  only the loopback device exists.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/cpp-testing/SKILL.md#L271) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .github/workflows/test.yml
  locator: frontend job, "Frontend tests and lint" step; test job, Ollama comment
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .github/workflows/mutation.yml
  locator: the mutation-tests step
  origin: unknown
  backed_by: stated
```

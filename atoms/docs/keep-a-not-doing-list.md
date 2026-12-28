---
number: 125
id: docs/keep-a-not-doing-list
title: Keep a list of what was decided not to change
kind: rule
summary: Record each deliberate decision not to change something, with its reason, in one file; check it before proposing a change and cite what it says.
scope: universal
applies_to: []
tags: [decisions, backlog, proposals, testing, automation]
params:
  not_doing: the path of the not-doing file
requires: []
conflicts: []
related:
  - docs/keep-a-dated-decision-log
  - docs/archive-completed-work
  - docs/list-deferred-options
  - testing/map-scenarios-to-code
  - testing/screenshot-only-fixture-content
enforced_by: []
status: draft
---

## Rule

When the user decides not to change something that looks like it should change (a known quirk kept,
an idea rejected, a gap accepted), record it in `{{not_doing}}`: a short heading naming the thing,
what was decided and why.

Before proposing a change, search that file for a prior decision on the same idea. If there is one,
cite it in the proposal and say what has changed since, or drop the proposal.

On a name match, open the list and read the entry. Do not propose a near-miss of a refused idea under a
new name, and do not list refused items as unfinished work in reviews or backlog scrubs.

## Why

Rejected ideas come back. Each new session, reviewer or audit finds the same "obvious" improvement and
reopens it, and the user re-argues a settled question. A list of what is deliberately not being done
answers it in one look, and keeps those items out of the to-do list.

## Seen in practice

Before the rule said so, agents proposed near-misses of refused ideas under new names, and listed refused
items as unfinished work in reviews and backlog scrubs.

## Variants

**What is not automated.** The same list, kept in the testing guide as a table of behaviors the project
has decided to leave to manual checks. Each row says what, why (brittle, costly to set up, low risk,
false confidence), and which manual checklist row covers it instead. Before writing an automated test
for one of them, read the row; reopening it is a decision for the user. Without it, every agent that
notices an uncovered behavior proposes a test for it, and the brittle ones get written and then fight
the suite.

The source's rows include stopping the backend mid-test, email-link flows, device install prompts,
reduced-motion timing, drag-and-drop mechanics in a simulated DOM ("false confidence") and pixel diffing
of screens ("diffs on font rendering and every intentional token tweak; near-zero defect catch"). The
last is a different answer from projects that keep visual regression suites.

**Postponed items.** A list of work put off for now, read before any review or recommendation. An
item on it is not suggested again until the team takes it up. An item that is postponed is removed
from the review document altogether, without a "moved" placeholder, and the review's counts are
corrected.

## In other rule sets

- [kentcdodds/kcd-skills](../../research/93--kentcdodds--kcd-skills--2026-12-23.md): "Decisions are written down, with the refused ones"
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/SCOPE.md#L22): "records one rejected concept and why"
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/brownfield-retrospective/SKILL.md#L120) (part): "A `wont-fix` must record its reason in the register"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/afg/references/trail.md#L9) (part): "a finding judged not worth acting on"

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Documentation, second bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: rules.proposal, third rule
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/not-doing.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-07-18
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: not-doing entry
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/testing/TESTING.md
  locator: Explicitly do NOT automate
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/ai-standards.mdc
  locator: Postponed Items Check
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/ai-local-standards.mdc
  locator: Postponed Items Check
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .cursor/rules/project-standards.mdc
  locator: Design and deferred work
  origin: unknown
  backed_by: stated
- repo: davidshq/sumquest
  commit: c6fbe19cf27d
  path: NOT-DOING.md
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: Deliberately not building
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/ruledex
  commit: a2caa6ddc7c8
  path: TODO.md
  locator: Deliberately not doing
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: docs/DEV-DECISIONS.md
  locator: 'v3.0.0: Changes we decided not to make'
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/adrs/ADR-0014-scope-and-excluded-features.md
  locator: Decision
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/DRY_OPPORTUNITIES.md
  locator: Acceptable Duplication (Do Not Chase)
  origin: unknown
  backed_by: stated
```

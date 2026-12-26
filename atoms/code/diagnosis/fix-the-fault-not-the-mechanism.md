---
number: 43
id: code/fix-the-fault-not-the-mechanism
title: Fix the fault, not the mechanism around it
kind: rule
summary: When one caller or setting breaks under a shared mechanism, fix that case; do not switch the mechanism off for everyone to make the symptom go away.
scope: universal
applies_to: []
tags: [debugging, configuration, root-cause]
params: {}
requires: []
conflicts: []
related:
  - code/every-exception-carries-its-reason
  - workflow/dont-change-dev-tooling-to-fit-agent-mistakes
  - testing/never-weaken-a-check-to-make-it-pass
enforced_by: []
status: draft
---

## Rule

When a shared mechanism (client-side navigation, a cache, a security header, a framework default)
fails for one form, page or deployment:

- Find what is wrong with that case: a wrong URL, a proxy that drops a header, a lifecycle the case
  does not handle.
- Fix that, or opt that one case out with its reason.
- Do not add a global switch that turns the mechanism off for every case. Do not bring back one that
  was removed.

## Why

A global opt-out makes the one symptom go away and loses the mechanism everywhere it worked. The real
fault stays, and comes back somewhere the opt-out does not reach. Global workarounds are also hard to
remove later, because nobody knows which of the cases still needs them.

## Seen in practice

A project enabled client-side form submission on its management pages. A form that posted to a
plain-HTTP action from an HTTPS page failed, and an earlier fix opted every form out. The guide now
says to build form actions with the framework's path helpers, and to make the reverse proxy forward
the original protocol. It forbids bringing back the blanket opt-out to cover a wrong action URL or
proxy setting.

## In other rule sets

- [JuliusBrussee/caveman](../../../research/128438--JuliusBrussee--caveman--2026-12-23.md)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/debugging-and-error-recovery/SKILL.md#L121) (part)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/cpp-build-resolver.md#L78) (part)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/agents-digest/gstack-AGENTS.md#L23) (part)
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md#L10) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Turbo navigation, first two paragraphs
  origin: unknown
  backed_by: incident
```

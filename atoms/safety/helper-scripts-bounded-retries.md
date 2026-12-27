---
number: 231
id: safety/helper-scripts-bounded-retries
title: A helper script is tried alone first and never retries without a limit
kind: rule
summary: A script the agent writes to run beside a check is first run by itself, and it caps its retries, above all its logins.
scope: universal
applies_to: []
tags: [scripts, retries, lockout]
params:
  max_attempts: the most attempts
  wait: the pause between attempts
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

A script you write to watch or run beside a check is tried alone first. It never retries without a
limit: a login or a connection is attempted at most {{max_attempts}} times, {{wait}} apart. When it
fails, stop it and find out why before starting it again.

## Why

An unbounded retry against anything with a lockout or a rate limit takes the resource away from the
real work that shares it.

## Seen in practice

An untested script that watched a test VM retried its login every second. The check's own login was
then refused, most likely because the account, which locks after ten failed logins, was locked.

## Variants

The source uses three attempts, 15 seconds apart.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"A script of Claude''s that runs beside a check…"'
  origin: agent
  backed_by: incident
  date: 2026-12-16
```

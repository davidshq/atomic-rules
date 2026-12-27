---
number: 270
id: testing/benchmark-with-interleaved-runs
title: Benchmark with interleaved runs on one machine
kind: rule
summary: Compare performance by alternating before and after runs on the same machine and comparing medians; never compare timings across machines or sequential batches.
scope: universal
applies_to: []
tags: [performance, benchmarks]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

To compare performance before and after a change, run both on the same machine, alternating them
(before, after, before, after...), and compare the medians. Do not compare timings from different
machines, or a batch of "before" runs with a later batch of "after" runs. Record each run's numbers with
the commit they came from. Treat performance budgets as soft assertions.

When a measurement option changes the timing itself (forcing garbage collection to measure live memory,
for example), do not compare its timings with runs made without it.

## Why

Machine load, thermal state and caches drift over minutes. Interleaving spreads that drift over both
sides equally; sequential batches put all of it on one side and report it as the change's effect.

## Further reading

- [benchstat](https://pkg.go.dev/golang.org/x/perf/cmd/benchstat): interleave the before and after runs, and run
  each benchmark at least 10 times.
- [LLVM: benchmarking tips](https://llvm.org/docs/Benchmarking.html): reducing noise on the machine.

## In other rule sets

- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/latency-optimization/measuring.md#L62)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-retune/references/noise-floor.md#L23)
- [ghostty-org/ghostty](https://github.com/ghostty-org/ghostty/blob/3b9972e41e7644502d808d324c3ba61697d490cd/src/terminal/compress/AGENTS.md#L63) (part)
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/nodejs-core/rules/commit-and-pr-guideline.md#L292) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Large-case memory and load benchmark
  origin: unknown
  backed_by: stated
```

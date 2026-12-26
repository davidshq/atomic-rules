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

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Large-case memory and load benchmark
  origin: unknown
  backed_by: stated
```

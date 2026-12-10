# Local Performance Tests

```sh
python -m scripts.benchmark_local
```

The script creates isolated state with 45 approved real recipes, 100 inventory lines, one saved 15-slot plan and 100 fictional initial cooking events. Mutation timings intentionally grow history afterward. Each named action has one warmup and 20 measured runs; evidence includes every duration, median, p95 and maximum. Target: every warm non-model action within 2 seconds. Cold fixture setup is reported separately.

Recorded result: all 10 action groups passed; worst measured run 28.24 ms (undo with setup cooking). Cold fixture setup: 0.836 seconds. See reports/local-performance-results-final.json for exact values/platform/Python. This is service-layer local timing, not browser rendering, hosted inference, network, multi-user load or stress certification. The baseline is a single local user; public load/scaling is out of scope. Browser/image loading and each teammate's hardware still need human verification.

Investigate any individual sample above 2 seconds rather than hiding it in an average. Preserve the failed report, optimize the demonstrated bottleneck and rerun the same workload without reducing it.

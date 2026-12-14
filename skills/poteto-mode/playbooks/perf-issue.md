### Perf issue

Define the user action, workload and metric. Capture a baseline trace. Check whether the dominant work can be removed before optimizing it.

Measure the same path after the change. Alternate at least five runs per version and report the median, range, delta and trace paths. Explain what bounds the result using the profile or counters. Rule out errors, skipped work, cache differences and noise. Relate a microbenchmark to the time a user waits.

For sustained optimization, keep the workload and regression checks fixed. Log each attempt with `show-me-your-work`. Commit improvements that exceed noise and pass the checks. Revert unsuccessful attempts. Include the evidence in the PR.

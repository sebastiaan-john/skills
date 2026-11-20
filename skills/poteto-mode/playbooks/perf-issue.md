### Perf issue

**You own the measurement story. Plan, review, verify the numbers.** Tie every fix to a measurement; reading source is not measuring.

1. Write the claim you expect to ship, in its final words ("export is 30% faster at p50 on the 60k-row dataset"), and the result that would change the decision. Then capture a baseline trace via the project's verification skill.
2. `how` to ground hypotheses; claim a perf ceiling only after running it.
   Most fixes come from eight strategy families. Use them as hypothesis generators, not a checklist. A family earns an attempt only when the trace shows the signal it names, and a focused fix for the dominant cost beats applying all eight.
   - **Elimination.** The cheapest work is work that doesn't run. Before optimizing the hot path, ask whether it needs to exist: a computation nobody consumes, a feature gate that's always off for this user, a sync that redundantly mirrors state, a legacy path kept "just in case". The trace shows what's slow, never that it's deletable, so this family needs the `how` pass, not the profiler. Deleting the work beats every other family when it applies.
   - **Divide and conquer.** The dominant cost scales with input size. Split the work so each piece touches less (chunk, shard, prune the search space) or so independent pieces run in parallel.
   - **Caching.** The same computation or fetch repeats on identical inputs. Store and reuse the result; name what invalidates it before claiming the win.
   - **Indirection.** The hot path does expensive work a cheaper intermediate could absorb: an index instead of a scan, a queue that shifts work off the interactive thread, a handle that lets a cheaper implementation swap in. Add the hop only when it removes more from the critical path than it adds.
   - **Batching.** Many small operations each pay a fixed overhead (RPC, query, syscall, draw call). Coalesce them to pay the overhead once per batch.
   - **Redundancy.** The wait hangs on one slow instance or attempt. Duplicate the work (replicas, hedged requests, speculative execution) and take the fastest result. This trades extra load for lower tail latency, so the trace has to show the wait dominates and the system has headroom.
   - **Lazy evaluation.** Cost lands on results that are never used or not needed yet (eager init on the boot path, rendering offscreen items). Defer the work until first use.
   - **Scheduling.** The work must happen, but not during the interactive moment. Move it to where nobody is waiting: idle callbacks, a background warmup after boot, precompute before the user arrives, cleanup after the frame commits. Unlike Lazy, Scheduling often runs the work *earlier* than the hot moment, or in its shadow. The win is perceived latency, so measure the interactive path, not total work done.
3. Plan the fix from the trace. Use `architect` for an unresolved structural decision. Review any delegated diff. Capture a post-fix trace. Verify each attempt before trying the next.
4. Parse and compare the artifacts (JSON to sqlite, diff). "Inconclusive" or wrong-surface is not a pass; flag it.
5. Explain the number before reporting it. Ask "why not double?" and name what bounds the result (a core, a lock, the disk, the network, the load generator) from a profile or counters taken during the run. Rule out errors, skipped or cached work, code that never ran, an untuned comparison side, and noise. Do the arithmetic: removing a piece that takes 10% of the run makes it at most about 11% faster, and a result past that limit measured a cache, a no-op, or a bug. Run each side at least 5 times, alternating (A, B, A, B) so warmup, caches, and drift favor neither, and report the median and range. Next to a micro result, measure the path a user waits on and give the micro result as its share.
6. Run **Opening a PR**, citing the measurement in the description.

For sustained improvement against a metric, loop this playbook with one commit per accepted win and a `show-me-your-work` row per attempt. Freeze the measurement and a regression gate before the first change, having shown the measurement moves when the code does. Accept a change only when the metric moves past noise and the gate stays green; otherwise revert it in full.

**Reply:** baseline number, post-fix number, delta, what bounds it, run count and spread, artifact path.

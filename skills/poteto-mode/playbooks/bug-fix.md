### Bug fix

Find the demonstrated cause, fix it, and verify the original failure path.

1. Establish the reported behavior and attempt a reproduction on the matching surface. Inspect code, logs, or captures as needed to construct the reproduction. If the runtime is inaccessible, make progress with available evidence and identify precisely what remains unverified; do not claim a fix is proven from source inspection alone.
2. Form and test plausible causes. Use instrumentation or targeted experiments where they distinguish hypotheses. Reuse a traced code path; invoke `how` or `why` only for a material gap in behavior or regression history. Parallelize independent evidence collection when useful.
3. Implement the smallest coherent fix. Use `architect` only if resolving the cause requires a consequential structural decision. Delegate a bounded investigation or implementation when it improves the work; do not require an agent for every fix.
4. Run the original failing path against the change. Add a focused regression test when it protects meaningful behavior and fits the existing test setup. A test-first loop can use that setup directly; an external `tdd` skill is optional. Keep the reproduction and fix together in a passing commit unless the user requests a different history.
5. Review the diff and verify accepted findings. Remove speculative changes unsupported by the evidence. Run affected checks, then deliver through **Opening a PR** if PR delivery is in scope.

**Reply:** the failure, demonstrated cause, fix, before/after verification, and any remaining limit. Summarize relevant output rather than pasting an entire log.

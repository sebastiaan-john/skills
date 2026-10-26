### Bug fix

Find the demonstrated cause, fix it, and verify the original failure path.

1. Establish the reported behavior and attempt a reproduction on the matching surface, using code, logs, or captures to construct it. If the runtime is inaccessible, make progress with available evidence and name precisely what remains unverified; source inspection alone does not prove a fix.
2. Form and test plausible causes, using instrumentation or targeted experiments where they distinguish hypotheses. Use `diagnosing-bugs` when the cause resists a first look. Reuse a traced code path; invoke `how` or `why` only for a material gap in behavior or regression history.
3. Implement the fix. Use `architect` only if resolving the cause requires a consequential structural decision.
4. Run the original failing path against the change. Use `tdd` when the bug has a cheap local test path. Keep the reproduction and fix together in a passing commit unless the user requests a different history.
5. Remove speculative changes the evidence does not support, then deliver through **Opening a PR** if PR delivery is in scope.

**Reply:** the failure, demonstrated cause, fix, before/after verification, and any remaining limit. Summarize relevant output rather than pasting an entire log.

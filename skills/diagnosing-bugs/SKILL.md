---
name: diagnosing-bugs
description: Investigate a hard bug, intermittent failure or performance regression when the cause is unclear.
---

# Diagnosing bugs

Find what causes the reported symptom and what evidence would rule it out. Use the affected callers, project decisions, logs and runtime in whatever order narrows the cause. A diagnosis request is read-only unless a fix is also authorized.

Reproduce the exact failure when feasible. Prefer a repeatable check that distinguishes broken from working behavior. For an intermittent failure, record the inputs and failure rate. For a slowdown, measure the affected path against a baseline. Minimize the case only while it helps distinguish causes. If a human must trigger the issue, `scripts/hitl-loop.template.sh` can capture the result.

Test competing explanations when the evidence leaves a real choice. Change one variable at a time when isolating a cause. If the runtime is inaccessible, continue with the evidence you can obtain and say what remains unverified. Ask for the missing input only when it blocks further progress.

Keep credentials in the environment. Redact secrets in commands, logs and captures. Remove temporary instrumentation and throwaway changes.

For a fix, rerun the original scenario, including the full input if you reduced it. Apply the test policy in `AGENTS.md`. When a permanent test qualifies, show it failing on the original bug and passing with the fix through the real caller. A scratch reproduction can prove a fix on its own.

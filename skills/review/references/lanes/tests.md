# Tests lane

Apply the project's test policy in `AGENTS.md` before reporting missing coverage. If a permanent test is unwarranted, accept a reproduction through the real feature. A cheap test path alone is no reason to add one.

For an eligible gap, show a reachable failure the existing checks miss. For a regression test, run it without the fix. Check that the expected outcome comes from the requirement and that the test exercises the actual caller, including integration boundaries.

When a test looks ineffective, break the behavior in an isolated copy and show that the test stays green. When it looks coupled to implementation, show it failing on a behavior-preserving change. Use the relevant probe for the claim. Check flaky tests for missing synchronization.

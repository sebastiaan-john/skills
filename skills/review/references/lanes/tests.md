# Tests lane

Would the tests catch this change breaking, and do they test behavior rather than implementation?

- A test calls the code the way its users do and asserts the result against an expected value derived from the requirement. Prove each finding with two real edits in your isolated checkout or a scratch clone, then run the tests. **Break the behavior** (a wrong value, a skipped or doubled effect): a test that still passes proves nothing. **Change the internals** with every observable result kept: a test that now fails is pinned to the implementation. Keep tests that catch the first and survive the second; rewrite or delete the rest.
- A bug fix has a test that fails without the fix. Run the test against the parent revision.
- A change at an integration boundary is tested across the full path, not only with the boundary mocked.
- Tests check the real thing, not a proxy: the actual value instead of a file mtime, the output artifact instead of a self-report or summary.
- The interface is the test surface. A test that reaches past a module's interface into internal state, or has to change whenever the implementation changes, is testing implementation. When the diff deepens a module, old tests on the shallow pieces it replaced should go. See `~/.agents/skills/codebase-design/DEEPENING.md`.
- Mocks stand in only for things the test cannot run. A mock of the module under test is a finding.
- A test that needs a sleep or a retry to pass is wrong. Show the flake by running it in a loop, and look for the missing synchronization.
- Snapshot tests that would accept any output change without a reviewer noticing.
- Missing coverage for an edge case the correctness of the change depends on. Break that edge case and show the suite stays green.

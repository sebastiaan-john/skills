### PR review prep

Make an existing PR easy to review without changing behavior.

1. Resolve the PR from the URL or current branch. Inspect commits, diff size, changed paths, generated files, and the description.
2. Identify what slows a reviewer: noisy commits, a stale description, unrelated changes, mechanical edits mixed with logic, missing tests, no obvious entry point. If the PR is too large to fix with notes, recommend splitting it instead of polishing around the problem.
3. Improve the description first: a TL;DR that matches the actual diff, core files separated from generated or mechanical ones, risky behavior changes, migration order, rollout, and test coverage called out, links to the issue or design doc.
4. Rewrite history only with the user's agreement. Before rewriting, record the original tree (`git rev-parse origin/<head>^{tree}`). Group commits in dependency order: schema or generated definitions, core logic, wiring, UI, tests. After rewriting, confirm the tree hash is unchanged and `git diff origin/<head> --stat` is empty. Do not push if the tree changed unintentionally, and never hide a behavior change inside a cleanup commit.

**Reply:** what a reviewer should read first, what changed in the description or history, and the tree-identity check.

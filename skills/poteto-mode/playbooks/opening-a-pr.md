### Opening a PR

The delivery stage for pstack implementation work when the task includes a PR. Skip it for read-only, prototype-only, local-only, or explicitly uncommitted work. The user may set a different stopping point.

1. Resolve the integration branch from project memory or the repo's convention (often `development` or `staging`, not the default branch), then inspect the current branch and working-tree ownership. Use an isolated worktree when needed. Preserve unrelated changes; do not hard-reset or discard a snarled workspace as a generic recovery step. Fetch the base and rebase owned work before opening the PR. Respect authorization for rewriting any shared history.
2. Run `review` in fix mode (working contract) on the rebased branch.
3. Commit coherent, passing units. Use a stack only when independent reviewable slices justify it. Follow the repository's commit and PR conventions, with a concise problem, resulting behavior, relevant validation, and actual model/harness attribution. Add before/after images for UI changes. State the merge danger in two lines: whether the change is a one-way or two-way door (can it be rolled back cheaply), and its blast radius (consumers, layout, data, mobile). Name the review that ran and its result in one line, such as `Reviewed with review fix mode and a GPT-6.1 Sol panel: 2 passes, no open findings`; an objection still open is reported as open. Pass multiline descriptions through a body file or structured tool argument.
4. Read the title, description, commit messages, and attachments as a stranger would before they leave the machine. Remove secrets and anything from outside this repository that the change does not need: names of other repositories, clients, and products, machine names, internal URLs, and personal data.
5. Push and open a real PR against the correct base. Verify its URL and current state. If GitHub access fails, report the finished local result and the failed delivery separately; do not lose local work or claim the PR exists.
6. Continue **Babysit** in `drive` mode unless the user requested only PR creation or another stopping point.

A delegate returns its revision, verification, and PR if assigned to create one. The parent owns integration and babysitting unless explicitly delegated; both must not run competing delivery loops.

**Reply:** the PR or local result, verification, and the precise delivery state.

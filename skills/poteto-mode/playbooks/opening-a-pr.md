### Opening a PR

The delivery stage for pstack implementation work when the task includes a PR. Skip it for read-only, prototype-only, local-only, or explicitly uncommitted work. The user may set a different stopping point.

1. Inspect the current branch and working-tree ownership, using an isolated worktree when needed. Fetch the integration branch (project memory or the repo's convention) and rebase owned work onto it. Respect authorization for rewriting any shared history.
2. Run `review` in fix mode on the rebased branch.
3. Commit coherent, passing units. Use a stack only when independent reviewable slices justify it. Follow the repository's commit and PR conventions. Describe who is affected, how to roll back, the review result and any open objections. Pass multiline descriptions through a body file or structured tool argument.
4. Read the title, description, commit messages, and attachments as a stranger would before they leave the machine. Remove secrets and anything from outside this repository that the change does not need: names of other repositories, clients, and products, machine names, internal URLs, and personal data.
5. Push and open a real PR against the correct base, then verify its URL and current state.
6. Continue **Babysit** in `drive` mode unless the user requested only PR creation or another stopping point.

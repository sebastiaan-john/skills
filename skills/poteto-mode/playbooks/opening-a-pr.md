### Opening a PR

The delivery stage for pstack implementation work when the task includes a PR. Skip it for read-only, prototype-only, local-only, or explicitly uncommitted work. The user may set a different stopping point.

1. Inspect the current branch, actual base, and working-tree ownership. Use an isolated worktree when needed. Preserve unrelated changes; do not hard-reset or discard a snarled workspace as a generic recovery step. Fetch the base and rebase owned work before opening the PR. Respect authorization for rewriting any shared history.
2. Complete one scoped quality review and the relevant behavior checks. Include sparse-comment cleanup. Reuse completed `simplify`, `deslop`, `no-comments`, or independent review findings instead of invoking equivalent passes again. Fix real findings and verify affected behavior.
3. Commit coherent, passing units. Use a stack only when independent reviewable slices justify it. Follow the repository's commit and PR conventions, with a concise problem, resulting behavior, relevant validation, and actual model/harness attribution. Add before/after images for UI changes. Pass multiline descriptions through a body file or structured tool argument.
4. Push and open a real PR against the correct base. Verify its URL and current state. If GitHub access fails, report the finished local result and the failed delivery separately; do not lose local work or claim the PR exists.
5. Continue **Babysit** in `drive` mode as part of pstack delivery unless the user requested only PR creation or another stopping point. Stop at merge-ready. A request to merge, land, ship, or arm merging routes to **Shipping** under that explicit authorization.

A delegate returns its revision, verification, and PR if assigned to create one. The parent owns integration and babysitting unless explicitly delegated; both must not run competing delivery loops.

**Reply:** the PR or local result, verification, and the precise delivery state.

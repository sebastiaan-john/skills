### Shipping

For an explicit request to merge, land, ship, or enable merging. A green PR or completed Babysit run alone does not authorize landing.

## Establish the verified run

Record the authorized PRs, their order, actual head/base revisions, and repository merge policy. The usual case is one PR into the repo's integration branch; a plain Git stack and, rarely, a Graphite-managed stack have their own sections below.

Have the relevant behavior independently verified for each PR against its base. Reuse a valid independent verdict for the same head and base; do not require a fresh agent merely because this stage began. A reviewer may handle sequential PRs if it verifies each separately. Return `PASS`, `PASS+NOTES`, or `FAIL` with evidence and revisions. CI status alone is not the behavioral verdict.

Land only the contiguous verified run from the root, within the authorized set. Record the ceiling. Changed code or base context requires reassessment and affected verification. Equal patch IDs help identify unchanged edits but do not prove behavior is unchanged on a different base.

## Graphite-managed stack (only when the repo uses Graphite)

1. Confirm local tracking matches the remote stack and the selected submission includes only the authorized, verified run. Use an isolated checkout with correct tracking; do not mutate other work to prepare it.
2. Use Graphite merge-when-ready for that run. Where supported by the installed CLI, `gt submit --merge-when-ready --always --update-only --no-interactive` forces the metadata update even on a no-op submit. Check the current CLI's scope and flags before running it; do not arm unverified ancestors or descendants accidentally.
3. Confirm arming in Graphite's own state. GitHub's `autoMergeRequest` does not establish Graphite queue state. Do not enable GitHub auto-merge on child PRs targeting parent branches.
4. Once the queue drains, observe it without restacking, syncing, or resubmitting those branches. Keep a frozen bottom-to-top list of the verified run for `../scripts/watch-pr/watch-pr` in queued mode. Stop at the authorized ceiling. Investigate a stalled queue before mutating it.

## GitHub

- **Independent PR targeting trunk:** use the repository's permitted merge method or merge queue for the verified head. GitHub CLI supports `--match-head-commit <sha>` to reject a changed head. Use auto-merge only when authorized and appropriate to the repository's queue policy; never bypass branch protection with admin overrides.
- **Plain Git stack:** land one verified root at a time. Never arm auto-merge on a child while it targets its parent. Confirm the root merged, inspect the next PR's actual base, and retarget/rebase the owned next slice onto the intended trunk as needed without retaining already landed commits. Reverify affected behavior and required checks on that head/base before landing it. Do not assume GitHub will reproduce Graphite's restacking or queue semantics.
- If safe continuation requires rewriting shared history without authorization, prepare the exact change and pause at that boundary. Do not fall back to a broad force-push or enable every PR at once.

Use the watcher or the hosting tool's status to observe completion. An armed queue is not a completed merge. Stop when the verified authorized run is merged, or report the specific remaining blocker while continuing independent authorized work.

**Reply:** what was independently verified, the method used, what actually merged, and the next gap or ceiling.

References: [Graphite command reference](https://graphite.com/docs/command-reference), [GitHub CLI merge reference](https://cli.github.com/manual/gh_pr_merge). Verify installed CLI behavior before execution.

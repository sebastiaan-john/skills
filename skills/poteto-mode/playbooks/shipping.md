### Shipping

For an explicit request to merge, land, or ship. A green PR or a finished Babysit run alone does not authorize landing; a merge named in the request does.

1. Resolve the target: the PR and the branch it merges into (the repo's integration branch from project memory, or the branch the request named, such as "development into master"). Record the head and base revisions and the repository's merge method.
2. Verify the head, not the checklist. Rerun the relevant checks at that head, drive the load-bearing behavior on the real surface, and read the PR's own review state. Reuse a verdict already recorded for the same head and base; a changed head or base needs reassessment.
3. Merge with the repository's permitted method. Use `gh pr merge --match-head-commit <sha>` so a head that moved after verification is rejected. Never bypass branch protection with admin overrides, and never enable auto-merge on a PR whose base is another unmerged PR.
4. For a chain of dependent PRs, land one verified root at a time: confirm it merged, retarget the next PR onto the intended base, reverify that head against its new base, then land it. Do not arm everything at once.
5. Run the post-merge steps the repo's memory names (migrations, a release PR from the integration branch to production) only when the request covered them. A named merge into a branch covers the migrations the repo's memory ties to that branch. Confirm the deployment landed through the repo's deploy surface rather than the merge event.

**Reply:** what merged, the exact head merged, verification run at that head, post-merge steps taken, and anything left for the human.

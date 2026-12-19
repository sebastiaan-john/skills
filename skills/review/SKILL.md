---
name: review
description: Review a diff, PR or working tree for proven bugs and simplifications. Use fix to apply findings and panel to request more models.
---

# Review

`review [lane ...] [fix] [panel]` reviews the requested scope. Default to a read-only verdict. Apply changes only for `fix` or an explicit request to make corrections. Use `panel` only on explicit request.

## Scope

Establish the intent, target and current revision. Check for an unfinished merge, rebase or cherry-pick before interpreting a diff. For a PR, resolve its actual base and head through the host, fetch both and diff `origin/<base>...<head>` so stacked changes stay separate. For a branch, use its merge base with the integration branch. Include local changes with `git diff $(git merge-base origin/<integration> HEAD)` and check `git status --porcelain` for untracked files. Respect any path restriction.

Account for renames and exclude generated files, vendored code, lockfiles, snapshots and binaries unless relevant. Check referenced assets through their callers. Deepen shallow history if needed. If there's no diff, say so and ask for the target instead of reviewing an arbitrary commit. An explicit whole-tree audit needs no diff or change status.

## Coverage

Lanes are questions for the reviewer. Named lanes narrow the review. Otherwise check correctness and simplification across the change and use the relevant references in `references/lanes/`.

| Concern | Lanes |
|---|---|
| Behavior, contracts, coverage and requirements | `correctness`, `blast-radius`, `tests`, `spec` |
| Input, permissions, secrets and outbound calls | `security` |
| Unnecessary complexity or compatibility, misleading comments | `structure`, `end-state`, `slop-comments` |
| TypeScript and React | `typescript`, `react` |
| Visible changes and components with variable content | `ui`, `break` |

Use **one independent reviewer** for the selected lanes, following [the reviewer brief](references/lane-brief.md) and the [delegation guide](../poteto-mode/references/harness.md) with the `review lanes` role. Review simple edits inline unless a panel was requested. If already assigned as the reviewer, do the work yourself.

Add a specialist only for a specific risk the reviewer cannot cover well. Give them that question alone. For an explicit panel, add one independent review of the scope per distinct `review panel` engine. Share render evidence where possible. If a reviewer needs a scratch route or a separate app instance, provide an isolated checkout with the exact changes under review, including relevant uncommitted files. Report any coverage gap.

## Verdict and fixes

Keep the revision stable while reviewers work. Verify each claim yourself on that revision. Merge duplicates by cause. Drop unreachable failures and speculative refactors. Lead with the most consequential proven bugs, then useful simplifications and verification limits. Separate existing problems from defects introduced by the diff. Only proven new bugs and regressions block a PR. These include verified violations of the UI reuse requirement in the [UI lane](references/lanes/ui.md). Explain how to reproduce them and give file and line references.

In fix mode, work on the target branch. Establish checks for the affected behavior, apply verified changes within scope, and rerun the checks and real flow. Undo any simplification that changes behavior. Follow the project test policy. Defer proposals that substantially expand the change.

Recheck small fixes yourself. After substantial delegated review findings are fixed, use a fresh reviewer for the affected behavior. Stop when no new bug is proven, a fixed bug recurs, or three passes have led to fixes. Report unresolved findings and protected actions. For standalone PR fixes that include delivery, hand remaining review threads to [Babysit](../poteto-mode/playbooks/babysit.md) in `threads-only` mode.

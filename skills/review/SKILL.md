---
name: review
description: Review a diff, PR, or working tree, including React and TypeScript code, by sending one focused subagent per review lane; fix findings when asked and add a cross-model panel for risky changes.
---

# Review

The lead scopes the change and sends one read-only subagent per relevant lane. Each lane answers one question in depth and reports everything it finds. The lead verifies, sorts, and in fix mode applies what holds up.

## Invocation

`review [lane ...] [fix] [panel]` on a PR, branch, paths, or the working tree. Lane ids are the file names in `references/lanes/`.

- Named lanes run only those lanes: `review slop-comments`, `review structure end-state`. Without names the lead picks lanes from the table.
- `fix` applies verified findings and loops to the stop rule. Without it the deliverable is the verdict, with no edits.
- `panel` also runs each picked lane on the panel engines. Add it without being asked for a substantial or contested change, or one that touches auth, permissions, data deletion, migrations, or billing.

## 1. Scope

Establish the target. For a named PR, read `baseRefName` and `headRefOid` with `gh pr view`, fetch both (`git fetch origin <baseRefName> <headRefOid>`), and diff with three dots: `git diff origin/<baseRefName>...<headRefOid>`. That excludes a stacked PR's parent and any newer base commits. For the working tree including uncommitted work, fetch and diff against the merge base with the remote integration branch: `git diff $(git merge-base origin/<integration> HEAD)` covers committed and uncommitted edits, and `git status --porcelain` lists untracked files. For a named branch, diff `origin/<integration>...<branch>`. For named paths, add `-- <paths>` to the working-tree command. Record the base revision, the diff command, the checkout path, and the changed paths. Each fix-loop pass records them again from the checkout holding the fixes, using the working-tree command, since fixes are not in the PR's remote head.

State the intent in one paragraph from the request, commits, PR description, or code. Question the intent only when evidence shows it is wrong. Load the spec or issue when one exists.

## 2. Pick lanes

| Lane | Tier | Runs when |
|---|---|---|
| `correctness` | strong | always |
| `structure` | strong | code changes |
| `end-state` | strong | always |
| `slop-comments` | fast | always |
| `blast-radius` | strong | a contract, data shape, default, or module other code depends on changes |
| `tests` | fast | code or tests change |
| `typescript` | fast | TypeScript changes |
| `react` | fast | React components, hooks, or Next.js routes change |
| `ui` | fast | user-visible UI changes |
| `security` | fast | input handling, auth, secrets, or outbound calls change |
| `spec` | fast | a spec or issue exists |

Strong is the harness's stronger-judgment worker and fast is its bounded-slice worker, per `../poteto-mode/references/harness.md`.

When the diff is small enough to hold whole, roughly under 50 changed lines in one concern, the lead reads the picked lane files and the lane brief's finding format, and reviews inline instead of fanning out. Later passes in the fix loop use the same mode. Named lanes and `panel` skip this small-diff shortcut.

## 3. Fan out

Spawn every picked lane at once, in the background and read-only, each with a prompt built from `references/lane-brief.md`. When the `ui` lane must launch the app, spawn it with isolation per `../poteto-mode/references/harness.md` (Isolation): a worktree when the target includes uncommitted or unpushed work, remote only for a pushed head. Pass the diff command and file pointers. A lane run through a bridge that cannot execute commands or write scratch files gets the diff pasted into its prompt. When the harness cannot spawn subagents, review inline lane by lane and say so. While lanes run, read the diff yourself so you can judge what comes back.

With `panel`, each lane except `ui` also runs once per panel engine, natively when the harness can run that engine and otherwise through a CLI bridge (`../poteto-mode/references/harness.md`). The engines are the `review panel` line in `~/.agents/pstack-models.md`; without it, GPT-6 Sol under a Claude lead and Opus 5.5 under a Codex lead. A model the user names is the panel for this request.

## 4. Judge

Wait for every lane of the pass before judging or fixing, so no lane reviews a tree that changed under it.

Apply `references/lead-judgment.md`. Merge duplicates across lanes, verify each finding at the current revision by tracing the path or running the code, and sort into groups. Severity follows demonstrated impact, not the lane's label, how many lanes raised it, or a rule's priority tag.

## 5. Fix

In fix mode, work on the target's own branch; for a named PR, check out its head branch, in an isolated worktree when the current tree holds other work. Apply verified Act on findings and the Consider findings worth their cost that stay inside the change's intent. A proposal that grows the scope goes in the report as a decision for the user. No refactor is too big when the evidence supports it, and no shim survives when a real fix is possible. Rerun the relevant checks and the real feature path.

The loop:

- After a pass that made edits, rerun the lanes whose scope the edits touched, with fresh subagents when fanned out; a panel reruns with them.
- After a pass that made no edits and found nothing new to fix, run one confirming pass on the picked strong-tier lanes (all picked lanes when none is strong). If it is also clean, stop.
- Give every later pass the findings already dismissed, with their reasons, so lanes do not raise them again.
- A finding that needs a user decision or a protected action goes in the report, not the loop. If a finding you already fixed comes back, stop and report it.
- After three passes that made edits, stop and report what remains instead of starting a fourth.

When `review` runs on its own against an already open PR and PR delivery is in scope, finish fix mode by handing its review threads to Babysit in `threads-only` mode (`../poteto-mode/playbooks/babysit.md`).

## Output

Lead with the verdict. Group findings and omit empty groups:

- **Act on.** Correctness, security, or maintainability problems that block the PR.
- **Consider.** Legitimate points whose cost may outweigh fixing now.
- **Noted.** Valid but not actionable at this stage.
- **Dismissed.** Wrong, out of context, or preference, with a one-line reason each.

Each finding gives file and line, the lane (and model in a panel), the evidence and how far it was proven, the impact, and the proposed change. Report spec conformance separately from code standards. Name the lanes run, the lanes skipped and why, and the models used. Keep the dismissed list; it is how the user overrides your judgment.

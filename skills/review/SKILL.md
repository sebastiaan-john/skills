---
name: review
description: Review a diff, PR, or working tree, including React and TypeScript code, with one subagent per lane. Behavior lanes prove bugs with a run; shape lanes name what a simpler shape removes. Fix mode applies both; panel adds a second model family for risky changes.
---

# Review

The lead scopes the change and sends one read-only subagent per relevant lane. Each lane answers one question in depth, and lanes come in two kinds:

- A **behavior** lane asks whether the code does the right thing. It reports only failures it proved with a run.
- A **shape** lane asks whether this is the code to keep. It names what a simpler shape would remove, with proof. The lead writes that code and keeps behavior unchanged.

The lead reruns each proof, checks each replacement against the shape bar, and in fix mode applies what holds up.

## Invocation

`review [lane ...] [fix] [panel]` on a PR, branch, paths, or the working tree. Lane ids are the file names in `references/lanes/`.

- Named lanes run only those lanes: `review slop-comments`, `review structure end-state`. Without names the lead picks lanes from the table.
- `fix` writes the shape removals, then fixes proven bugs, and loops to the stop rule. Without it the deliverable is the verdict, with no edits.
- `panel` also runs each picked lane on the panel engines. Add it without being asked for a substantial or contested change, or one that touches auth, permissions, data deletion, migrations, or billing.

## 1. Scope

Establish the target. For a named PR, read `baseRefName` and `headRefOid` with `gh pr view`, fetch both (`git fetch origin <baseRefName> <headRefOid>`), and diff with three dots: `git diff origin/<baseRefName>...<headRefOid>`. That excludes a stacked PR's parent and any newer base commits. For the working tree including uncommitted work, fetch and diff against the merge base with the remote integration branch: `git diff $(git merge-base origin/<integration> HEAD)` covers committed and uncommitted edits, and `git status --porcelain` lists untracked files. For a named branch, diff `origin/<integration>...<branch>`. For named paths, add `-- <paths>` to the working-tree command. Record the base revision, the diff command, the checkout path, and the changed paths. Each fix-loop pass records them again from the checkout holding the fixes, using the working-tree command, since fixes are not in the PR's remote head.

Exclude lockfiles, snapshots, generated output, vendored code, and binaries as pathspecs, and name what you excluded. Confirm the file count dropped by exactly the files named: `*.lock` misses `package-lock.json` and `pnpm-lock.yaml`, and `**/dist/**` needs `:(glob,exclude)` to catch a root-level `dist/`. Review a rename as a move (`--find-renames=40%` when the file was also edited), and deepen a shallow clone (`--deepen=50`, then `200`) before declaring the base unresolvable. A font or image a component references stays in scope through the code that references it. Before diffing, check for a tree mid-rebase or mid-merge (`git rev-parse --git-path rebase-merge`, `rebase-apply`, `MERGE_HEAD`, `CHERRY_PICK_HEAD` exist); `git diff` succeeds there and returns something that is not the change, so stop and say so.

When the tree is clean and `HEAD` is not ahead of the merge base, there is no change to review. Never fall back to the last commit on your own; it is often a merge or someone else's work. State the branch, the last commit by short SHA and subject, and any open PR on the branch, then offer three routes and wait: that last commit, a target the user names, or a whole-tree audit with no status column.

State the intent in one paragraph from the request, commits, PR description, or code. Question the intent only when evidence shows it is wrong. Load the spec or issue when one exists.

## 2. Pick lanes

| Lane | Kind | Runs when |
|---|---|---|
| `correctness` | behavior | always |
| `blast-radius` | behavior | a contract, data shape, default, or module other code depends on changes |
| `tests` | behavior | code or tests change |
| `security` | behavior | input handling, auth, secrets, or outbound calls change |
| `spec` | behavior | a spec or issue exists |
| `ui` | behavior | user-visible UI changes |
| `break` | behavior | a component is added, or a changed component renders text, lists, or data it does not author |
| `structure` | shape | code changes |
| `end-state` | shape | always |
| `slop-comments` | shape | always |
| `typescript` | shape | TypeScript changes |
| `react` | shape | React components, hooks, or Next.js routes change |

When the diff is small enough to hold whole, roughly under 50 changed lines in one concern, the lead reads the picked lane files and the lane brief's contract for each kind, and reviews inline instead of fanning out. Later passes in the fix loop use the same mode. Named lanes, `panel`, and the `break` lane skip this small-diff shortcut; `break` always renders.

## 3. Fan out

In fix mode the lanes run in two waves. Before the first, name the checks that exercise the change: its tests, the type check, the real feature path. When none exercises it, build the smallest one first, because a refactor with nothing holding behavior still is a guess. The shape wave goes first, and the lead writes the removals it accepts and reruns those checks. The behavior wave then runs on the edited tree, so it also catches what the refactor broke. Without fix mode the tree does not change, so every picked lane runs in one wave.

Spawn every lane of a wave at once and read-only, on the `review lanes` engine from `~/.agents/pstack-models.md` (by default `claude:opus`; another provider's model goes through T3's `delegate_task`), each with a prompt built from `references/lane-brief.md`. The brief goes in the prompt. When lanes share it through a file instead, write the file with the harness's file tool (Write in Claude Code, `apply_patch` in Codex, `write_file` in Antigravity), outside the repository and outside `/tmp` (which is cleaned between days), and spawn only after the write has returned; a shell heredoc can be refused by a repository hook, and lanes spawned in the same turn start without the brief. When the `ui` or `break` lane must launch the app, it stays in the thread's worktree. While lanes run, read the diff yourself so you can judge what comes back.

With `panel`, each lane except `ui` and `break` also runs once per panel engine, so a risky change gets both model families. Establish through T3's capability listing that it can run each engine; when it cannot, skip that engine and say so. The engines are the `review panel` line in `~/.agents/pstack-models.md`; without it, another provider from `../poteto-mode/references/harness.md` (skipping any engine already running the lanes).

## 4. Judge

Wait for every lane of the wave before judging or fixing, so no lane reviews a tree that changed under it.

Apply `references/lead-judgment.md`: merge duplicates across lanes, rerun each behavior finding's command at the current revision, rerun each shape removal's proof and check it against the shape bar in `references/lane-brief.md`, give each a status, and sort into the Output groups. Severity follows demonstrated impact, not the lane's label, how many lanes raised it, or a rule's priority tag.

## 5. Fix

In fix mode, work on the target's own branch; for a named PR, check out its head branch, in an isolated worktree when the current tree holds other work. From the shape wave, write each removal that meets the bar and stays inside the change's intent, then rerun the named checks; revert any that turns one red. From the behavior wave, fix each proven bug at the cause until its command shows the output the intent requires; no shim survives when a real fix is possible. A proposal that grows the scope goes in the report as a decision for the user. Keep the diff sized to the change's goal: record its changed-line count before the first pass and after the last, report both, and when review grew it, cut before adding more. If fixing a batch of findings or adding their tests would roughly double the diff or push defensive code outside the change's real failure modes, stop and report the remaining findings to the user instead of writing them. Rerun the relevant checks and the real feature path.

The loop:

- The shape wave runs once.
- After a behavior pass that made fixes, rerun the behavior lanes whose scope the fixes touched, with fresh subagents when fanned out; a panel reruns with them. Stop when a pass proves nothing new.
- A finding that needs a user decision or a protected action goes in the report, not the loop. If a bug you already fixed comes back, stop and report it.
- After three behavior passes that made fixes, stop and report what remains instead of starting a fourth.

When `review` runs on its own against an already open PR and PR delivery is in scope, finish fix mode by handing its review threads to Babysit in `threads-only` mode (`../poteto-mode/playbooks/babysit.md`).

## Output

Lead with the verdict: whether a proven bug remains open. Omit empty groups:

- **Bugs.** Proven behavior failures, each with its command, the output, the output the intent requires, and the fix or its state. Introduced and regression bugs block the PR.
- **Shape edits.** Written in fix mode and proposed otherwise, each with what it removed. Shape edits do not block a PR.
- **Dropped.** For each lane, the count and the reason: no run, the run did not reproduce, unreachable input, not simpler, outside the intent, or preference. Name the notable ones in a line each; this list is how the user overrides your judgment.

Each item gives file and line, the lane (and model in a panel), and its status. Pre-existing bugs go in their own short list after the groups, at most three, highest impact first. Report spec gaps apart from the other bugs. Name the lanes run, the lanes skipped and why, and the models used.

## Before you finish

| Mistake | Fix |
|---|---|
| One stray uncommitted edit reviewed instead of the branch | Diff from the merge base and report committed and uncommitted counts separately |
| Only the `+` side of the diff read | Search the `-` side against `references/removed-signals.md` |
| A behavior finding kept on reading alone, such as a visual claim from source | Drop it unless its command or render reproduces at the current revision |
| A shape finding kept because it reads better but removes nothing | Drop it as preference |

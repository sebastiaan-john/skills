---
name: catch-up
description: Reassess one old thread and bring its work up to date when the user says "catch up" or "catch me up".
---

# Catch up

Recover the goal, decisions, branch and PR from this thread. For a recap across conversations use `recall`. For a handoff to execute, follow [Session pickup](../poteto-mode/playbooks/session-pickup.md).

For questions and summary-only requests, assess the work and give the recap without changing anything. Otherwise follow `AGENTS.md` for approvals, including messages, data deletion and force-pushes to shared branches. Never merge or close a teammate's PR.

## Is the work still needed?

Check the live PR, linked issues and competing work. Fetch the actual PR base and head, or the integration branch if there's no PR. Compare both sides since divergence. Check the original problem against the current code. A closed PR can leave a bug unfixed, and a squash merge can leave the branch looking unmerged.

Drop only with clear evidence that the goal is met, obsolete or covered by a better replacement. When uncertain, keep the thread open and name the missing evidence.

## Drop

- Give the reason and link the evidence. Close only this thread's own obsolete PRs and issues. If a teammate's open PR takes over, keep the shared issue open. Prepare a short handoff linking both PRs and asking them to flag it if theirs won't land. Post only when authorized.
- Stop only resources this task started, using recorded handles. Verify a PID's command before stopping it. Leave shared resources, unidentified processes and user edits alone. Report any leftovers.
- In T3 Code, unwatch this task's PR if watched. Once all required actions succeed, call `t3_thread_organize` with `action: "settle"` last and give a short receipt. Leave the thread open on failure or pending approval.

## Continue

Check for changed APIs, ownership, assumptions and moved or deleted code. If the goal still matters but the approach no longer fits, describe the smallest rewrite and stop before pushing.

If there's no task branch to update, go straight to the recap. For this thread's open PR, record the fetched head SHA. If the checkout is dirty, in use or differs from that head, work from the recorded SHA in a disposable worktree. Without an open PR, update only a clean local task branch and leave it local. If it has edits, skip the rebase and report them.

Rebase onto the fetched base. Review `git range-diff` and the final diff, then run focused checks. Push a verified PR update with `--force-with-lease=<ref>:<recorded-sha>` only when authorized.

## Recap

Keep the thread open. Give a brief recap in plain language.

- What problem still matters and why?
- What's built? Link the PR or issue and report the update, checks and live review status.
- What's left? List up to three concrete blockers or tasks.
- Recommend one next action or decision.

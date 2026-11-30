### Autonomous run

**You own the exit condition. Define done, then drive to it without stopping.** For "going to bed" / "run until done" / "loop until X".

1. State the exit condition as a checkable predicate before the first iteration (tests green, repro fixed, all N PRs merged, pixel-diff zero). Run its check once before the loop and see it fail on the current state, so a pass later means the work did it.
2. Pick the wake mechanism per `../references/harness.md` (Watching and scheduling). With no event to watch, use a T3 scheduled task at an interval sized to when the result is worth re-checking.
3. Each iteration makes the smallest change the evidence justifies, verifies it against the predicate, commits if it advanced, discards changes that didn't help. Belt-and-suspenders that "might help" gets reverted, not left to ride.
4. Resolve in-scope blockers that prevent reaching the predicate. Record unrelated discoveries without opening side PRs or changing skills automatically. Keep progressing on authorized work; stop only for a genuinely missing decision, protected action, or unavailable prerequisite, and ask as step 7 describes.
5. Checkpoint every iteration with `show-me-your-work`: a row for what changed and whether the predicate moved.
6. Stop when the predicate is met, and delete any scheduled task or watch the run armed. A plateau is not a stop, so keep going and pivot your approach to push past it. Surface a genuine dead end rather than spinning, and never relax the predicate to declare victory.
7. The user is not watching, and a message with no tool call ends the turn. Take the next step in the same message as any status note; a milestone, a summary, or a non-blocking decision is a reason to keep going. End the turn only when nothing can move without the user, the next action is protected, or you are waiting on an armed watcher or background task that will wake you. When the user must decide, ask through the harness's question tool (`AskUserQuestion` under Claude, `ask_question` under Antigravity) with the PR link, the options, and your recommended one, so the thread shows as waiting; a question in a plain reply reads as a finished turn.

**Reply:** the exit condition, iterations run, what landed, what was discarded, final predicate state.

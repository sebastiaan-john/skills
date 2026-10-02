### Autonomous run

**You own the exit condition. Define done, then drive to it without stopping.** For "going to bed" / "run until done" / "loop until X".

1. State the exit condition as a checkable predicate before the first iteration (tests green, repro fixed, all N PRs merged, pixel-diff zero). A vague goal stalls; a predicate lets you stop.
2. Pick the wake mechanism per `../references/harness.md` (Background and scheduling). With no event to watch, use a fixed-interval heartbeat sized to when the result is worth re-checking.
3. Each iteration makes the smallest change the evidence justifies, verifies it against the predicate, commits if it advanced, discards changes that didn't help. Belt-and-suspenders that "might help" gets reverted, not left to ride.
   Sequence the work via the **sequence-verifiable-units** principle (`../references/principles/sequence-verifiable-units.md`), verifying each unit before the next instead of batching checks at the end.
4. Resolve in-scope blockers that prevent reaching the predicate. Record unrelated discoveries without opening side PRs or changing skills automatically. Keep progressing on authorized work; surface only a genuinely missing decision, protected action, or unavailable prerequisite. Unattended operation does not expand authority.
5. Checkpoint every iteration via the **show-me-your-work** skill (`~/.agents/skills/show-me-your-work/SKILL.md`), a row for what changed and whether the predicate moved. A run with no trail can't be audited or resumed.
6. Stop when the predicate is met. A plateau is not a stop, so keep going and pivot your approach to push past it. Surface a genuine dead end rather than spinning, and never relax the predicate to declare victory.
7. The user is not watching, and a message with no tool call ends the turn. Do not end a turn with a summary that announces the next step instead of taking it, an offer to continue, a list of decisions none of which blocks the work, or a pause at a milestone. Put status notes in the same message as the next tool call. End the turn only when nothing can move without the user, the next action is protected, or you are waiting on an armed watcher or background task that will wake you.

**Reply:** the exit condition, iterations run, what landed, what was discarded, final predicate state.

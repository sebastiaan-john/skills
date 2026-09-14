### Hardcore review

For "hardcore review", "mega review", "run second-opinion and ask <model> for thermo-nuclear and code-review, fix any issue found", "zero tech debt", or any request that names a PR and says fix everything. The goal is code that merges clean and stays maintainable; no refactor is too big if the evidence supports it.

1. Establish the target: the named PR, the working tree, or the diff since the integration branch, including uncommitted work. State the intent in a paragraph.
2. Run `review` in fix mode with every rubric lens, and the end-state lens in particular: rework from the intended design, delete compatibility paths with no consumer, one clear flow over mode flags. Check the current docs of every library and service the diff touches before judging idiomatic use.
3. Spawn the other-provider reviewer with the model the user named (a named model is an override for this request; without one, use the review panel from `~/.agents/pstack-models.md`). Give it the same intent, diff, and rubric. If the user asked for computer use, let it drive the real UI and return screenshots. Triage its findings with `../../review/references/lead-judgment.md`.
4. Fix every verified finding. Rerun the affected checks and the real feature path. Loop back to step 2 on the new revision until a pass returns no new real findings; two clean passes in a row is the stop.
5. Check the PR's own review threads (bots and people) at the current revision. Fix real ones, dismiss the rest with a reason, and resolve every thread.
6. Commit and push. Merge if the request said to, into the branch it named; otherwise stop at merge-ready and say so.

**Reply:** the verdict, what was fixed and what was dismissed with reasons, the reviewer model actually used, verification run, and the delivery state.

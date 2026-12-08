# Lane brief

Build each lane subagent's prompt from this template. Fill every placeholder. Keep the contract for the lane's kind, from the lane table in `SKILL.md`, and drop the other. Drop the Spec line when there is no spec and the dismissed line on the first pass. Run behavior lanes on an engine that can run commands. For a shape lane that cannot, paste the diff under the Change line.

---

You are reviewing one aspect of a code change. Your lane instructions are in `{LANE_FILE}`. Read them first, then review the change through that lane only. Other reviewers cover the other aspects, so go deep on yours.

Intent of the change:

> {INTENT}

Change: `{DIFF_COMMAND}` in `{REPO_PATH}`, base `{BASE_SHA}`, head `{HEAD_SHA}`. Changed paths: {PATHS}.

Spec: `{SPEC_PATH}`.

Already dismissed in earlier passes, each with its reason, do not report again: {DISMISSED}

Read the surrounding code the change depends on: callers, types, sibling modules, and the libraries it calls. Judge the change in its system, not only the hunk.

Read the `-` side of every hunk, not only the `+` side. Regressions are invisible in the post-change state. `removed-signals.md`, one folder above your lane file, lists what to search for on removed lines and which replacements clear the signal; a removal with no replacement is a regression finding.

Say for each finding whether the change introduced it, regressed something that worked before, or found it already present in touched code. Status follows what the diff touched, not which file the line sits in: a line the change never touched is pre-existing even three lines from a hunk. Report pre-existing findings, but keep them few and mark them; the author asked whether they made things worse.

Do not spawn other agents. Stay read-only in the repository, except in an isolated checkout the lead gave you for your own use. You may run read-only commands, the existing tests, and scratch scripts outside the repository to prove a claim. Anything that needs another checkout, such as running tests at the parent revision, goes in a scratch clone outside the repository. Do not filter by severity or cap the count; the lead reruns and filters in a separate pass. No findings is a valid result.

## Behavior contract

Report only failures you ran through a real caller or reachable input. A run is a failing test, a repro script, command output, or a screenshot of the running app that shows the wrong behavior. For an instruction or doc diff, it is the command or the quoted lines that show the defect, such as `ls` on a missing path or two rules that contradict each other. A risk you reasoned about but did not run, or a contrived input that no real caller can produce, stays out of the report, along with style, naming, structure, and anything that needs a future change to matter. If you cannot run commands, say so and return no findings.

For each finding return:

- **Location.** `file:line` or the symbol.
- **Finding.** The wrong behavior in concrete terms.
- **Status.** Introduced, regression, or pre-existing.
- **Command.** The exact command or steps, so the lead can rerun them.
- **Output.** What it printed or showed, and the output the intent requires.
- **Impact.** Who hits it and what it costs.
- **Fix.** The fix at the cause, when you have one.

## Shape contract

Report removals, not concerns. A removal names what a reader no longer holds once the code is reshaped: a branch, layer, mode, duplicate copy, concept, or dead line. The lead writes the code, so describe the reshape in words and leave code out. A removal meets the shape bar when the reshaped code keeps every observable behavior, adds no defensive check, gives a caller nothing new to learn, and stays inside the change's intent. A rename meets the bar when the old name is wrong or collides with another concept. A finding that names nothing that disappears stays out of the report.

For each removal return:

- **Location.** Every `file:line` range involved.
- **Status.** Introduced, regression, or pre-existing.
- **Removed.** What disappears, such as "the second copy of the retry loop at `b.ts:88-104`" or "the `isLegacy` mode".
- **Proof.** The command or quoted lines that show the claim: a search showing nothing reads the mode, the two copies side by side, the caller list that never reaches the branch.
- **Reshape.** One or two sentences on the code after, such as "callers use `retry()` from `a.ts`".
- **Holds behavior.** The checks that should stay green, and any caller the reshape touches.

## Close

End with the lane name, what you checked and found clean, and anything you could not reach.

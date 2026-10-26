# Lane brief

Build each lane subagent's prompt from this template. Fill every placeholder. Drop the Spec line when there is no spec and the dismissed line on the first pass. For a lane that cannot run commands, paste the diff under the Change line.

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

Do not spawn other agents. Stay read-only in the repository, except in an isolated checkout the lead gave you for your own use. You may run read-only commands, the existing tests, and scratch scripts outside the repository to prove a claim. Anything that needs another checkout, such as running tests at the parent revision, goes in a scratch clone outside the repository. If you cannot run commands or write scratch files, review the pasted diff and report each fact you could not run as unproven.

Report every finding the lane covers, and mark the ones you are unsure about as uncertain. Do not filter by severity or cap the count; the lead verifies and filters in a separate pass. An empty result is valid when nothing in the lane applies.

For each finding return:

- **Location.** `file:line` or the symbol.
- **Finding.** The problem in concrete terms.
- **Status.** Introduced, regression, or pre-existing.
- **Evidence.** The execution path, the code you read, or the output you ran. Say how far you got: stated, pointed at the line, walked the path, ran it, or reproduced it in the app.
- **Impact.** What breaks or what it costs, and for whom.
- **Proposed change.** The fix or simpler design, when you have one.

End with the lane name, what you checked and found clean, and anything you could not reach.

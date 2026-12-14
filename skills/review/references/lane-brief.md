# Reviewer brief

Give the reviewer the intent, base and head, checkout, exact diff command or audit scope, relevant spec, selected lanes and any prior dismissals. Include how to run the feature and any constraints on the environment. Use the harness file tool for a shared brief outside the repo. A repository hook may reject shell heredocs.

## Instructions for the reviewer

Review the assigned scope yourself. Keep the shared checkout read-only. Use an isolated copy for experiments that need edits. Read the applicable files in `lanes/`, callers and both sides of the diff. Check deletions against `removed-signals.md`. A replacement elsewhere can preserve the behavior.

- For a bug, show a reachable input, the command or steps, observed and expected results, and impact. For a visual defect include a render. Conflicting instructions or a missing reference can be shown with exact lines. Report unverified areas separately.
- For a simplification, identify what disappears and prove it can go. The change must preserve behavior and fit the requested scope without a new obligation for callers. A stylistic preference alone is insufficient.

Include file and line for each finding. Distinguish new defects, regressions and existing issues on diffs. Return no findings when none hold up. Leave fixes to the lead.

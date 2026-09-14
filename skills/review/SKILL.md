---
name: review
description: Review a diff, PR, or working tree; fix findings or run adversarial multi-model review when asked.
---

# Review

One review pass over a change, judged against its intent. The default deliverable is a verdict with triaged findings. Fixes are applied only when asked.

## Scope and intent

Establish the diff: the files or PR the user named, or the whole working tree including uncommitted work against the repo's integration branch. Read enough surrounding code (callers, types, sibling modules) to judge the change in its system, not just in the hunk.

State the intent in one paragraph from the user's message, commit messages, PR description, or the code. Review whether the change achieves that intent well. Question the intent only when the evidence shows it is wrong.

If a spec or issue exists, load it. Spec conformance is one of the lenses.

## The pass

Read `references/rubric.md` and apply the lenses that fit. A one-line fix does not need the structural lens. Trace every suspected bug to a concrete execution path before reporting it. For each fact the change's safety depends on, prefer running the code over reasoning about it, and say how far you got.

Verify each finding at the current revision. Severity follows demonstrated impact. A review with no supported findings is a valid result.

## Modes

- **Report** (default). Findings only, no edits.
- **Fix.** When the user asks to fix, apply findings you verified: correctness fixes, end-state rework, slop removal, comment cleanup. No refactor is too big when the evidence supports it, and no shim survives when a real fix is possible. Rerun the relevant checks and the real feature path, then review the new revision again; two clean passes in a row is the stop. Check the PR's own review threads at the current revision and resolve every one.
- **Adversarial.** When the user asks for a second opinion, a multi-model review, or the decision is contested: spawn one read-only reviewer per configured engine through `../poteto-mode/references/harness.md` using `references/reviewer-prompt.md`, then judge their findings with `references/lead-judgment.md`. A model the user names is the reviewer for this request. Model diversity is the signal. Agreement identifies claims to verify, not their correctness.
- **Spec.** When a spec or issue is available, report spec conformance separately from code standards so one axis does not mask the other.

## Output

Lead with the verdict. Group findings by bucket and omit empty buckets:

- **Act on.** Correctness, security, or maintainability problems that would block the PR.
- **Consider.** Legitimate points whose cost may outweigh fixing now.
- **Noted.** Valid but not actionable at this stage.
- **Dismissed.** Wrong, nitpicky, or missing context, with a one-line reason each.

Each finding gives file and line, the evidence, the practical impact, and the proposed change. In adversarial mode, name which models raised it and any material disagreement. Keep the dismissed list. It is how the user overrides your judgment.

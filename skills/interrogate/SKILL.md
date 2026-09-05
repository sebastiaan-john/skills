---
name: interrogate
description: Run an explicitly requested adversarial or multi-model review of a design or code change.
---

# Interrogate

Spawn one reviewer per configured engine to adversarially review code changes. Each model gets the same prompt and rubric. The adversarial signal comes from model diversity, not assigned personas. Models differ in blind spots, priors, and reasoning patterns. Agreement identifies claims to check, not their correctness. A finding raised by one model can be decisive when the evidence supports it.

The deliverable is a synthesized verdict. Do NOT auto-apply changes.

## Step 1, Determine Scope

Identify what to review from context:

- If the user points at specific files or a diff, use that
- Establish the actual base and committed diff, then include relevant staged, unstaged, and untracked files when the request concerns in-progress work
- If the user's message references recent work, gather the relevant files

Package the diff (or file contents) plus any surrounding context files the reviewers need to understand the code.

## Step 2, State the Intent

Before spawning reviewers, state the intent explicitly. What is this code trying to accomplish? Derive this from:

- The user's message
- Commit messages
- PR description if one exists
- The code itself

Write one clear paragraph. Reviewers challenge whether the work achieves the intent well, not whether the intent itself is correct. Infer a reasonable scope from the request and available evidence. Ask only when a missing distinction would materially change the review.

## Step 3, Spawn Reviewers

Launch independent reviewers through `../poteto-mode/references/harness.md`. Use the configured `interrogate reviewers` list or its bounded panel default. State the actual models and any substitutions. Use read-only permissions with the tools needed for the evidence. The lead continues inspecting the change while reviewers work.

Read `references/reviewer-prompt.md` and fill in the template with:
1. The stated intent
2. The diff or file contents
3. The review rubric from `references/rubric.md`
4. The code-quality lens from `references/code-quality-review.md`

The same filled template goes to all reviewers, so every model applies the code-quality lens.

Each reviewer produces structured findings as described in the prompt template.

## Step 4, Synthesize

As results come back, build a unified picture:

1. **Parse all findings** from the reviewers
2. **Identify consensus**. Record independently repeated findings, then verify them at the current revision.
3. **Identify lone-model findings**. Evaluate them by evidence and impact, not vote count.
4. **Deduplicate**. Different models may describe the same issue differently. Merge these and note which models raised it.
5. **Note disagreements**. If one model flags something and another explicitly says the opposite, that's useful context for the verdict.

## Step 5, Lead Judgment

You are the lead reviewer, a pragmatic senior engineer, not a neutral aggregator.

Read `references/lead-judgment.md` for the full framework. Reviewers only see a slice of the codebase. You have the full context (the goal, the constraints, the timeline, which tradeoffs were already considered). Use that context aggressively.

Categorize every finding using these buckets:

- **Act on**. Real issues affecting correctness, security, or maintainability given the actual goals. These would block a real PR.
- **Consider**. Legitimate points, but you're not sure they outweigh the cost of addressing them right now. Worth the user's attention.
- **Noted**. Technically valid but not actionable. Context-dependent, premature optimization, or low-impact given the current stage.
- **Dismissed**. Wrong, nitpicky, or missing context. Brief explanation why.

For each finding, include:
- Which model(s) raised it
- The category (act on / consider / noted / dismissed)
- A one-line rationale for the categorization

## Output

Lead with the verdict and actionable findings. Include file locations, evidence, practical impact, and which claims you dismissed with reasons. Identify reviewer models and material disagreements. Omit empty categories and an agreement map unless they help explain a contested conclusion. A review with no supported findings is valid.

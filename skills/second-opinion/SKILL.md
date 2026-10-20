---
name: second-opinion
description: Ask another model for a focused read-only perspective on a specific uncertainty or decision.
---

# Second Opinion

Ask the other model for a focused, workspace-aware perspective without letting it edit files. Use this to compare reasoning, catch blind spots, validate a plan, review code, or get an alternative approach.

## Model selection

- A Claude lead asks Codex; a Codex lead asks Claude.
- Honor an explicit user choice of model.

## Ask

Run the question as one read-only delegate on the harness's own delegation tool, targeting the other provider from its capability listing (`../poteto-mode/references/harness.md`). Root it at the current workspace and forbid writes. The prompt:

```text
Give a thoughtful second opinion. Think deeply, apply common-sense reasoning, and call out blind spots or weak assumptions.

Question:
{question_or_decision_under_review}

Context:
{relevant_files_snippets_constraints_failed_attempts_or_command_output}

Respond concisely with assumptions, risks or disagreement points, and your recommendation.
Do not modify files or run write operations.
```

## Use the opinion

Use the other model's answer as a reasoning aid, not a verdict. Look for blind spots, better framings, missing risks, and alternative approaches. Integrate the useful parts into your next step. Surface the second opinion to the user only when they asked to see it, when it changes your recommendation, or when a meaningful disagreement remains.

## Failure handling

- When the harness lists no provider for the other model, say so and give your own judgment; do not fall back to the same model and call it a second opinion.
- When the delegate fails on permissions or auth, show the important error text and ask whether the user wants to troubleshoot. Do not retry with broader permissions unless the user explicitly asks.

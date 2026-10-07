---
name: reflect
description: Review the current task for supported, reusable lessons and propose or apply explicitly requested skill improvements.
---

# Reflect

Use when the user requests reflection or asks to capture lessons. A correction, a long task, or several tool calls does not trigger this workflow on its own.

1. Use the active conversation and its artifacts. If a transcript is needed, locate only the current task's record using its identity and workspace. Do not scan unrelated conversations. A concise evidence digest is sufficient when a transcript is unavailable.
2. Identify concrete behavior worth changing, the evidence for it, and the smallest durable improvement. Separate repeated patterns from one-off outcomes. Prefer correcting or deleting a conflicting rule over adding another rule. Look in these places, each with the signal that makes it worth raising:
   - **Navigation**: the session spent long finding a file or a hidden dependency between files. A pointer in the instruction file or a doc fixes it.
   - **Automated checks**: the agent made a mistake a lint, type, test, or filesystem check would catch. Read the repo's own check command and CI first; an existing check that is unwired or silently broken is the finding. A repo with no guardrail at all is a finding.
   - **Coding standards**: review missed something. Classify it first. A mechanical violation (a fixed pattern, a banned API, an import shape, a file location) becomes a deterministic check, not a rule. Prose standards are for judgment calls no check can make.
   - **Instruction files**: a steering line that belongs in a standard or a check instead, and no-op lines that do not change behavior against the model's default.
   - **Tool economy**: an expensive or token-heavy tool call, CLI, or MCP that a cheaper path replaces.
   - **Information access**: a crucial fact was unavailable to the agent, such as dev server logs or read-only access to a service.
3. Review directly for a bounded lesson. For a broad retrospective, delegate distinct judgment, tooling, or alternative-approach questions using the relevant templates in `references/` and `../poteto-mode/references/harness.md`. Use read-only permissions with the evidence tools required. Do not require three reviewers and a separate synthesizer for every reflection.
4. Verify findings against the transcript and current files. Consider whether a simple check or better data structure would enforce a real invariant more reliably than prose, but do not create tooling for a subjective preference merely to avoid instructions.
5. Return proposed changes when the user asked for reflection. If the user already authorized edits, load `writing-for-agents` and apply the scoped improvements without another approval round. Validate affected instructions and any executable behavior. New skills need a distinct reusable purpose; do not create one to preserve a one-off story.

Do not file backlog tickets, send messages, modify global settings, or edit unrelated skills automatically. Report a meaningful unresolved follow-up locally. Summarize applied or proposed changes and the evidence that supports them; omit empty categories and speculative lessons.

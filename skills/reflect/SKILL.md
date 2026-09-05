---
name: reflect
description: Review the current task for supported, reusable lessons and propose or apply explicitly requested skill improvements.
---

# Reflect

Use when the user requests reflection or asks to capture lessons. A correction, a long task, or several tool calls does not trigger this workflow on its own.

1. Use the active conversation and its artifacts. If a transcript is needed, locate only the current task's record using its identity and workspace. Do not scan unrelated conversations. A concise evidence digest is sufficient when a transcript is unavailable.
2. Identify concrete behavior worth changing, the evidence for it, and the smallest durable improvement. Separate repeated patterns from one-off outcomes. Prefer correcting or deleting a conflicting rule over adding another rule.
3. Review directly for a bounded lesson. For a broad retrospective, delegate distinct judgment, tooling, or alternative-approach questions using the relevant templates in `references/` and `../poteto-mode/references/harness.md`. Use read-only permissions with the evidence tools required. Do not require three reviewers and a separate synthesizer for every reflection.
4. Verify findings against the transcript and current files. Consider whether a simple check or better data structure would enforce a real invariant more reliably than prose, but do not create tooling for a subjective preference merely to avoid instructions.
5. Return proposed changes when the user asked for reflection. If the user already authorized edits, apply the scoped improvements without another approval round. Validate affected instructions and any executable behavior. New skills need a distinct reusable purpose; do not create one to preserve a one-off story.

Do not file backlog tickets, send messages, modify global settings, or edit unrelated skills automatically. Report a meaningful unresolved follow-up locally. Summarize applied or proposed changes and the evidence that supports them; omit empty categories and speculative lessons.

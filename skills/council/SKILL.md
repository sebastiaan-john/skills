---
name: council
description: Run three independent reviews of the same question, proposal or diff when the user asks for council or /council.
---

# Council

Use only when the user asks to convene the council. A question about council or a routine review leaves it idle.

## Run a round

1. State the decision and the exact material under review. When implementing a change, address known issues and outstanding PR feedback first, then run the relevant checks. Skip fixes to an approach the user wants to replace.
2. Read `council members` in `~/.agents/pstack-models.md`. A user selection overrides it. If the role is missing, use `claude:opus`, `codex:gpt-6.3-astra` and `antigravity:gemini-4-neon`. Use one model per provider at high effort unless explicitly configured otherwise. Verify availability through T3. Report missing members and ask before substituting.
3. Give everyone the same request, constraints, revision or proposal, and evidence. Ask for an independent recommendation, the strongest objection and what would change their mind. For code reviews only, share the project's test policy and verification results and ask each member for a score out of 10. Ask code reviewers to show how to reproduce each defect, flag redundant tests and accept run evidence where the project requires no permanent test.
4. Launch the three read-only delegates in parallel using the [delegation guide](../poteto-mode/references/harness.md). Keep the other answers private until the round ends.
5. Check findings as they arrive. Keep the shared checkout unchanged until its readers finish. Wait for every member unless the user marks one as non-blocking. Give that member a separate snapshot and proceed without waiting. Treat late results as feedback and omit their scores.

## Decide

Give your recommendation, the evidence behind it and any unresolved disagreement. Verify claims yourself. A vote or a score cannot settle a factual dispute.

Advice and read-only reviews end after one round. When fixes are authorized, apply the findings you verified within scope, rerun checks and give fresh reviewers the updated change. Stop when no substantive issue remains, a fixed bug recurs, or three rounds have led to fixes. Report anything still open. Never expand scope to raise a score.

For code reviews, record the round count and a table with one row per resolved model and one column per round. Write `no score` for a missing rating. When PR delivery is in scope, update the `## Council review` section of the PR description above the model and harness credit. Otherwise put the table in the reply. Never post a separate comment.

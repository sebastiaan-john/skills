---
name: thermo-nuclear-code-quality-review
description: Perform an explicitly requested strict maintainability audit of abstractions, state ownership, and unnecessary complexity.
---

# Strict code quality review

Be demanding about maintainability and ambitious about meaningful simplification. This is a review unless the user also requests fixes. Establish the actual files or diff, including relevant uncommitted work, and inspect the surrounding contracts.

## What to challenge

- Scattered feature checks or contradictory states that a clearer model could remove.
- Abstractions that expose internals, duplicate concepts, or add layers without hiding meaningful complexity.
- Feature logic in a shared layer that makes unrelated callers carry its policy.
- Redundant representations, duplicated rules, and compatibility machinery with no remaining consumer.
- Unproved type assertions, weak boundaries, or unnecessary optionality that cause a concrete correctness or maintenance problem.
- Files and modules that mix responsibilities so changes require understanding unrelated behavior. File length is a clue, not an automatic threshold or a reason to split one coherent concept.
- Comments that narrate code or compensate for an unclear local expression. Keep concise docstrings that add useful caller information, including for internal functions, and necessary constraints and directives. Their existence is not proof that a redesign is required.

For each structural proposal, show the current cost and a plausible simpler design. Prefer deleting complexity over redistributing it among more files. Do not presume every diff has a dramatic restructuring opportunity, a new conditional is inherently bad, or every wrapper and cast is unjustified.

## Evidence and verdict

Verify each finding at the current revision. Distinguish demonstrated regressions from optional improvements. Severity follows impact, not rhetoric, file size, or the number of reviewers who agree. A speculative better design is not a blocker until its concrete benefit and applicability are established.

Return a small set of actionable findings with file locations, evidence, impact, and the proposed improvement. Explain meaningful dismissed concerns. Be direct, with no finding quota or canned demand to restructure. A strict review with no supported findings is valid.

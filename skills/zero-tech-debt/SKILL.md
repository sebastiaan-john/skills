---
name: zero-tech-debt
description: Rework a change as if the intended UX and architecture existed from day one, deleting compatibility cruft and accidental complexity.
---

# Zero Tech Debt

Rework the change from its intended end state: the code that should exist if the requirement had been known from day one. The steps and the list of what to flag live in review's end-state lane, `~/.agents/skills/review/references/lanes/end-state.md`. This skill applies that lane as edits instead of findings, in the current agent.

1. Read the lane and work its steps against the change.
2. Fix every flagged item that holds up: delete compatibility nothing consumes, reshape around the final product surface, and move shared rules to one place. Keep the rework to what makes the final shape coherent.
3. Verify the intended flow, including the deleted assumptions that affect navigation, permissions, or persisted state.

**Reply:** the end state, what you deleted or reshaped, and how you verified it.

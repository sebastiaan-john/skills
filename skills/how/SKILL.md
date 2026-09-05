---
name: how
description: Explain how code or a subsystem works, or critique its current structure, using the actual implementation.
---

# How

Trace the relevant path from input or trigger to observable result. Explain what the implementation does, where important state lives, and which constraints a caller must know. Use `why` only when historical intent is part of the question.

## Explore

Start with the user's target and the relevant entry point. Read callers, core types, state transitions, and tests as needed. State a reasonable interpretation of an ambiguous target and proceed with read-only inspection. Ask only when the missing distinction would materially change the answer.

A narrow question stays in the current agent. For a broad subsystem, delegate independent exploration angles through `../poteto-mode/references/harness.md` when that improves coverage. Give each explorer a specific path or question, read-only scope, and a concise evidence return. Reuse existing findings and continue your own useful exploration while they work. `references/explorer-prompt.md` contains a template.

Stop when you can explain the requested path and its important limits. Do not read every adjacent module or spawn an explainer just to rewrite findings you already understand.

## Explain or critique

Lead with the direct answer, then develop the flow in the detail the user needs. Use concrete examples and file links. A small diagram can help when it explains relationships more clearly than prose. `references/explainer-prompt.md` is optional guidance for longer walkthroughs, not a mandatory response template.

For a critique, distinguish observed defects from tradeoffs and preferences. Support each actionable claim with current code or behavior. Use `references/critique-rubric.md` when a structured architectural assessment is useful. Request an independent critic for a contested or consequential conclusion, not to satisfy a fixed panel size.

Verify delegate claims and write your own synthesis. Label uncertainty and missing evidence. This is a read-only task unless the caller also authorized a change; an explanation does not end in a PR or an implementation handoff that starts itself.

---
name: architect
description: Sketch interfaces, types, and module ownership for a consequential design decision before implementation.
---

# Architect

Resolve the structural decision that could otherwise lock the implementation into the wrong shape. A function boundary alone is not a reason for architecture work.

## Ground and sketch

Read the affected callers, data flow, and existing constraints. Reuse exploration already completed in this task. Use `how` or `why` only when behavior or historical rationale is still an important unknown.

Write the caller's intended usage first, then the types, signatures, ownership, and module boundaries it needs. Keep the sketch in the response or a scratch artifact, out of production code. `references/rationale-template.md` provides a format for larger designs.

Consider another shape when a real tradeoff remains; one design is enough when constraints make the choice clear. Use `arena` for competing implementations or designs whose difference can be evaluated. Screen every candidate against `references/design-red-flags.md`.

## Decide and continue

If implementation is already authorized, continue without a new approval round. If the request is a design assessment or asks for a checkpoint, return the sketch and stop before implementation.

During implementation, revise the sketch when evidence shows a missing requirement or incorrect ownership. A repeated workaround across callers is a reason to revisit the design; one legitimate edge case is not. Reuse valid evidence and rerun only the affected design or verification work.

## Delegation

Independent candidate work uses the `architect runners` role through `../poteto-mode/references/harness.md`, or the guide's Model routing when the role is unset. Give each runner the same problem, distinct evaluation criteria, and `references/runner-prompt.md`.

## Result

Return the proposed API/data shape, ownership, reason for the choice, the consequential tradeoff, any unresolved product decision, and the implementation or decision boundary reached. Include alternatives only when their tradeoff helps the reader assess the choice.

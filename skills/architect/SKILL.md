---
name: architect
description: Sketch interfaces, types, and module ownership for a consequential design decision before implementation.
---

# Architect

Resolve the structural decision that could otherwise lock the implementation into the wrong shape. A function boundary alone is not a reason for architecture work.

## Ground and sketch

Read the affected callers, data flow, and existing constraints. Reuse exploration already completed in this task. Use `how` or `why` only when behavior or historical rationale is still an important unknown.

Write the caller's intended usage first, then the types, signatures, ownership, and module boundaries it needs. Keep a small sketch in the response or a scratch artifact; do not add nonfunctional scaffolding to production solely to demonstrate a design. `references/rationale-template.md` provides a format for larger designs.

Consider another shape when a real tradeoff remains. Use `arena` for deliberately competing implementations or designs whose difference can be evaluated. Do not require multiple agents or two designs when existing constraints make the choice clear. For candidate review, use `references/design-red-flags.md` and prefer interfaces that hide meaningful complexity without creating pass-through layers.

## Decide and continue

Explain the selected shape, the consequential tradeoff, and any unresolved product decision. If implementation is already authorized, continue without a new approval round. If the request is a design assessment or asks for a checkpoint, return the sketch and stop before implementation. Preserve explicit visual-selection and production boundaries.

During implementation, revise the sketch when evidence shows a missing requirement or incorrect ownership. A repeated workaround across callers is a reason to revisit the design; one legitimate edge case is not. Reuse valid evidence and rerun only the affected design or verification work.

## Delegation

Use the current agent for a bounded decision. Independent candidate work can use the configured `architect runners` role through `../poteto-mode/references/harness.md`; absent configuration, use the harness defaults: Opus for Claude delegates, inheritance for Codex, and Fable only when the hardest work warrants it. Assign each candidate the same problem and distinct evaluation criteria. Verify the synthesis yourself.

## Result

Return the proposed API/data shape, ownership, reason for the choice, and the implementation or decision boundary reached. Include alternatives only when their tradeoff helps the reader assess the choice.

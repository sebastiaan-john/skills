### Feature

Carry the behavior change through implementation, review, verification, and the agreed delivery point.

1. Understand the affected path and acceptance criteria. Reuse existing exploration; use `how` only for an unresolved behavior question.
2. Name the data shape, ownership, and important integration boundaries before writing logic.
3. Implement in coherent units. A delegated slice gets explicit file ownership and success criteria; the lead reviews its diff before integrating it.
4. Exercise the changed behavior on its matching surface and run relevant checks.
5. Deliver through **Opening a PR** when PR delivery is in scope. Otherwise present the verified local result.

**Reply:** the resulting behavior, consequential design choice, verification, delivery status, and unresolved limits.

### Feature

Carry the behavior change through implementation, review, verification, and the agreed delivery point.

1. Understand the affected path and acceptance criteria. Reuse existing exploration; use `how` only for an unresolved behavior question.
2. Name the data shape, ownership, and important integration boundaries. Use `architect` for a consequential unresolved design choice. Explore competing candidates only when their tradeoff matters.
3. Implement in coherent units. Delegate independent slices when useful, with explicit file ownership and success criteria. Keep a coupled change with one owner. A small feature can stay with the lead; a substantial delegated change gets independent review. The lead continues integration or verification work while delegates run.
4. Exercise the changed behavior on its matching surface and run relevant checks. Add focused durable tests where they protect the behavior. Do not generate a permanent verification skill or commit scratch probes merely to satisfy a stage.
5. Review the diff for correctness, scope, simplicity, and sparse comments. Verify findings and fix the real ones. Use an existing independent review rather than stacking equivalent passes. Recheck affected behavior after fixes.
6. Deliver through **Opening a PR** when PR delivery is in scope. Otherwise present the verified local result. Keep commits coherent and passing; do not split one small feature into a stack solely to increase PR count.

**Reply:** the resulting behavior, consequential design choice, verification, delivery status, and unresolved limits.

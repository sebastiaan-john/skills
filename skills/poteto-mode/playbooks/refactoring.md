### Refactoring

Change structure while preserving the requested behavior.

1. Establish the behavior contract from current callers and tests. Add a characterization test or a scratch comparison only where a meaningful gap would otherwise make the refactor hard to verify, and add it before the structure moves. A passing typecheck and lint pin no behavior.
2. State the structural improvement: clearer ownership, fewer invalid states, reduced duplication, or a simpler interface. Use `architect` if a consequential design choice remains.
3. Make small behavior-preserving changes. When an internal API is replaced, also search string references and documentation for its callers.
4. For a larger migration, compare old and new outputs or replay the same inputs when practical, and investigate differences.
5. Revert scope the structural improvement does not need. Deliver through **Opening a PR** when included in the task; otherwise return the local result.

**Reply:** the structural improvement, behavior preserved, verification evidence, and delivery status.

### Refactoring

Change structure while preserving the requested behavior. A discovered feature or unrelated bug does not silently join the refactor.

1. Establish the behavior contract from current callers and tests. Reuse existing coverage. Add a characterization test or a scratch comparison only where a meaningful gap would otherwise make the refactor hard to verify.
2. State the structural improvement: clearer ownership, fewer invalid states, reduced duplication, or a simpler interface. Use `architect` if a consequential design choice remains; an ordinary rename or extraction does not require parallel designs.
3. Make small behavior-preserving changes. Migrate callers and delete a replaced internal API in the same wave. Search string references, documentation, and external consumers when relevant. Delegate repetitive independent slices only when file ownership and integration are clear.
4. Verify the affected behavior after each coherent unit. For a larger migration, compare old and new outputs or replay the same inputs when practical. Run the relevant existing checks and investigate differences.
5. Review the result for correctness and reduced complexity. Keep comments sparse. Revert unnecessary scope and fix verified findings. Deliver through **Opening a PR** when included in the task; otherwise return the local result.

**Reply:** the structural improvement, behavior preserved, verification evidence, and delivery status.

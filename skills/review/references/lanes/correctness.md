# Correctness lane

Does the code do what the intent says, on every path a real caller can reach? Does it fix the cause or hide a symptom?

## Behavior

- Edge cases: empty input, null or undefined, boundary values, very large input, string encoding, off-by-one, type coercion, overflow.
- Error handling: errors caught, propagated, or silently swallowed. Does the sad path leave usable state?
- State: races, stale closures, dangling references, state left half-applied when a step fails.
- Idempotency: what happens if the operation runs twice, or a previous run crashed halfway? "It depends on what was left behind" means a missing reconciliation step.
- Concurrency: when several actors touch the same mutable state, is access serialized by structure (locks, phases, exclusive ownership) or by a convention that will not hold?
- Async: an awaited value used after its owner unmounted or was cancelled, ordering assumptions between promises, missing cleanup.

Trace each suspected bug to a concrete execution path. For "this could be null", show the call chain that makes it null, or mark the finding uncertain. Prefer running the code over reasoning about it when that is cheap.

## Cause versus symptom

Read beyond the changed files: callers, callees, types, sibling modules. Understand why the code exists before judging whether the change addresses the right layer.

- A guard clause that masks a deeper invariant violation.
- Retry logic that hides a broken contract.
- A cast that silences a modeling error.
- A fix in module A that belongs in module B's contract.
- A comment or convention saying "don't do X" where a type, lint, or runtime check could make X impossible.

For each workaround, name why it is needed and what the proper fix would be.

## Prompt and docs diffs

For instruction files, correctness means: rules that conflict with each other or with another file, references to files or skills that do not exist, and steps that cannot be followed with the tools the harness has.

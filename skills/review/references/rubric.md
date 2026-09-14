# Review rubric

Review through whichever lenses are relevant. Not every lens applies to every change. Use judgment.

## Correctness

Does the code actually do what the intent says it should?

- Edge cases: empty inputs, nil/undefined, boundary values, concurrent access
- Error handling: are errors caught, propagated, or silently swallowed?
- Off-by-one, type coercion, integer overflow, string encoding
- State management: race conditions, stale closures, dangling references
- Does the happy path work? Does the sad path work?
- Idempotency: what happens if this operation runs twice, or if a previous run crashed halfway? If the answer is "it depends on what state was left behind," there's a missing reconciliation step.
- Concurrency: if multiple actors can touch the same mutable state (files, branches, shared data), is access serialized structurally (locks, sequential phases, exclusive ownership), or by conventions that won't hold?

When you find a potential bug, trace the execution path. Don't just flag "this could be nil". Show the call chain that makes it nil.

## Root causes vs. symptoms

Is the code fixing the actual problem or papering over a symptom?

Answering this often requires looking beyond the changed files. Read the surrounding code (callers, callees, type definitions, sibling modules) and understand the architecture the change lives in. Use the tools available to you (Read, Grep, Glob) to explore. Follow the call chain. Read the types. Understand why the code exists before judging whether the change addresses the right layer.

- Guard clauses that mask a deeper invariant violation
- Retry logic that hides a broken contract
- Type casts that silence a modeling error
- If you see a workaround, ask: why is the workaround needed? What would a proper fix look like?
- A fix in module A that should really be a fix in module B's contract
- Instructions where structure would be better: if the fix is a comment saying "don't do X" or a convention someone has to remember, ask whether it could instead be a type constraint, a lint rule, or a runtime check that makes the wrong thing impossible

## Structural integrity

Does the code fit well into the system it's part of?

- Boundary discipline: is validation at system boundaries, or scattered through business logic? Validate data once where it enters the system, then trust it internally.
- Abstraction level: is the code mixing high-level orchestration with low-level detail?
- Coupling: does this change introduce dependencies that will make future changes harder?
- Data model fit: do the data structures match the actual access patterns? The right structure makes downstream code obvious; the wrong one fights you at every turn.
- Bolted-on vs. integrated: was the change patched onto the existing design, or does it read as if the design always accounted for it? If the new requirement had been known from the start, would the code look like this?
- Legacy dual-paths: does the change introduce a new API while keeping the old one alive? If there are no external consumers, migrate callers and delete the old path in the same wave. Don't leave compatibility layers that will become permanent.

Don't penalize simple code for lacking abstraction. Premature abstraction is worse than duplication.

## Verification

Can you tell that this code works from reading it?

- Are there tests? Do they test behavior or implementation details?
- Are there assertions/invariants that would catch regressions?
- If this is a bug fix: is there a test for the bug?
- If this touches an integration boundary: is the full path tested?
- Check the real thing, not a proxy: if the code checks liveness via file mtime or cached state instead of reading the actual value, that's a verification gap.
- For delegated or async work: does the code verify actual output artifacts, or does it trust self-reports and summaries?

## Complexity budget

Is the complexity justified by what the code accomplishes?

- Code that could be simpler without losing correctness or clarity
- Abstractions that serve only one call site
- Configuration or parameterization for cases that don't exist yet
- Dead code, unused imports, vestigial parameters
- Over-engineering: "just in case" code paths with no current callers
- Obsolete compatibility paths kept alive for transitional stability that's no longer needed. If the migration is done, delete the scaffolding
- Does the user experience justify the complexity? Every feature, control, and option should earn its place. Half-finished features are worse than missing ones.

Simpler is better unless simpler is wrong. Three lines of duplication beat a premature abstraction.

## Security

Only flag security issues you can actually trace through the code. "This could be an injection vector" without showing the input path is not useful.

- User input flowing to dangerous sinks (SQL, shell, eval, innerHTML) without sanitization
- Authentication/authorization gaps in new endpoints
- Secrets in code, logs, or error messages
- TOCTOU (time-of-check-time-of-use) in security-critical paths

## Blast radius

What does this change break somewhere else? Listing callers is not the job; grep finds those in a second. The job is the breakage grep does not show: a changed contract a distant module relied on, a serialized shape another service parses, a default a caller assumed.

For each fact the change's safety depends on, get as far down this list as is cheap, and say where you stopped:

1. You said so. Worthless on its own.
2. You pointed at the line, a real `file:line` or the library's own source.
3. You walked the failure step by step and it does not reach.
4. You ran it: a script or test that calls the real code and fails loud if you are wrong.
5. You reproduced it in the running app.

A safety fact you cannot get to step 4 is reported as unproven, not as settled. Step 4 is usually one small script that imports the same library the app ships and calls the exact function in question.

## Maintainability

Be demanding about maintainability and ambitious about meaningful simplification, without assuming every working implementation needs restructuring.

- Scattered feature checks or contradictory states that a clearer model would remove.
- Abstractions that expose internals, duplicate concepts, or add layers without hiding meaningful complexity.
- Feature logic in a shared layer that makes unrelated callers carry its policy.
- Redundant representations, duplicated rules, and compatibility machinery with no remaining consumer.
- Unproved type assertions, weak boundaries, or unnecessary optionality that cause a concrete correctness or maintenance problem.
- Files or modules that mix responsibilities so a change requires understanding unrelated behavior. File length is a clue, not a threshold.

For each structural proposal, show the current cost and a plausible simpler design. Prefer deleting complexity over redistributing it across more files. A speculative better design is not a blocker until its concrete benefit is established.

Fowler's smells, as labelled judgment calls that a documented repo standard overrides: mysterious name, duplicated code, feature envy, data clumps, primitive obsession, repeated switches, shotgun surgery, divergent change, speculative generality, message chains, middle man, refused bequest. Skip anything tooling already enforces.

## Comments

The preference is sparse comments with useful docstrings. Flag narration, section banners, phase labels, conversation history, doc comments that repeat names or types, commented-out code, and stale claims. Confirm a stale claim against nearby code; an unexplained comment is not proof the constraint is false.

Keep concise function and class docstrings that help a caller use the code correctly, including internal code. Input ordering, units, retry behavior, and non-obvious constraints earn their place. Keep license notices and necessary tool directives. Inspect a lint or type suppression before flagging it; removing one can change the build. A function does not need documentation merely because it exists or has side effects, and a comment's existence is not evidence that the design is wrong.

## Slop

Patterns that read as generated rather than written for this codebase:

- Extra comments inconsistent with local style.
- Defensive checks or try/catch blocks on trusted internal paths.
- Casts to `any` or equivalent used only to silence the type checker.
- Deep nesting that early returns would flatten.
- Names or comments that only make sense to someone who watched the change happen.
- Backwards compatibility with code that never shipped: an alias, signature, or data shape that existed only earlier in the same branch.

## End state

Judge the change from the intended end state, not from the historical path that produced the patch.

- State the intended end state in a sentence. Would the code look like this if the requirement had been known from day one?
- Check for real callers, external consumers, and persisted data before accepting a preserved mode, prop, wrapper, route alias, or fallback. Delete what the intended contract no longer needs.
- Prefer one clear component or flow over mode flags. Feature flags, permissions, route gating, URL state, and command naming belong in one place, not duplicated across pages or hidden in view components.
- Names should describe product intent, not implementation history.

## Spec conformance

When a spec or issue exists, report separately:

- Requirements the spec asked for that are missing or partial.
- Behavior in the diff that was not asked for.
- Requirements that look implemented but whose implementation is wrong.

Quote the spec line for each finding. Code that follows every standard but implements the wrong thing fails here; code that does exactly what was asked but breaks conventions fails elsewhere. Keeping the axes separate stops one from masking the other.

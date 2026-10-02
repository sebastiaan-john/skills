# Structure lane

Is there a restructuring that keeps the behavior and makes the implementation dramatically simpler? Be ambitious. Do not stop at "this could be a bit cleaner". Look for the "code judo" move: a reorganization that uses the existing architecture better so whole branches, helpers, modes, conditionals, or layers disappear. Prefer deleting complexity over rearranging it.

The lead filters what you report, so propose the ambitious version when you see it. Show the current cost and the simpler design for each proposal.

## Questions for every meaningful change

- Is there a move that makes this dramatically simpler? Can it be reframed so fewer concepts, branches, or layers are needed?
- Does the change improve or worsen the local architecture? Did a cohesive module become more coupled, more stateful, or harder to scan?
- Did the diff add branching where a better model should exist? Do repeated conditionals signal a missing type, table, or state machine?
- Is the logic in the right file, layer, and package? Did feature logic leak into a shared path, or internals leak through an API?
- Does each abstraction earn its keep, or is it a wrapper, identity helper, or pass-through?
- Did the diff add casts, optionality, `unknown`, `any`, or ad-hoc object shapes that hide the real invariant?
- Does the codebase already have a canonical helper for this?
- Is independent work serialized for no reason, or can related updates leave state half-applied?
- Do the data structures match the access patterns? The right structure makes downstream code obvious.

## Module depth

Read `~/.agents/skills/codebase-design/SKILL.md` and use its terms (module, interface, depth, seam, adapter, leverage, locality) in findings.

- Apply the deletion test to each module the diff adds or grows. If deleting it makes complexity vanish, it was a pass-through. If complexity would reappear across its callers, it earns its keep.
- Flag shallow modules: an interface nearly as complex as the implementation, or a cluster of small modules a caller must learn together to do one thing. Propose the deeper module and where its seam goes. For a cluster with I/O dependencies, `DEEPENING.md` in the same skill classifies how the deepened module gets tested.
- Flag a seam with one adapter. A port, interface, or injection point with no second implementation (production plus test counts as two) is indirection.
- Flag internal seams exposed through the interface only because tests use them.

## Flag

- A complicated implementation where a reframing would delete whole categories of complexity.
- A refactor that moves code around without reducing the concepts a reader must hold.
- A file pushed from under 1,000 lines to over 1,000 lines by this change. Ask whether it should be decomposed first; waive only for a clear structural reason.
- New conditionals bolted onto unrelated flows, one-off booleans, nullable modes, or flags that complicate existing control flow. Treat "weird ifs in random places" as a design problem, not a nit.
- Narrow edge-case handling in the middle of an already busy function.
- Generic "magic" handling that hides a simple data shape.
- Copy-pasted logic, or a bespoke helper next to a canonical one.
- Validation scattered through business logic instead of done once at the boundary.
- High-level orchestration mixed with low-level detail.
- "Temporary" branching likely to become permanent.
- Code smells, as judgment calls a documented repo standard overrides: mysterious name, duplicated code, feature envy, data clumps, primitive obsession, repeated switches, shotgun surgery, divergent change, speculative generality, message chains, middle man, refused bequest. Skip what tooling already enforces.

## Remedies to prefer

- Delete a layer of indirection rather than polishing it.
- Reframe the state model so conditionals disappear instead of being centralized.
- Move the ownership boundary so the feature becomes a natural extension of an existing abstraction.
- Turn special cases into a simpler default flow with fewer exceptions.
- Replace condition chains with a typed model, lookup table, or explicit dispatcher.
- Separate orchestration from business logic. Extract a pure function.
- Split a large file along a real responsibility boundary.
- Reuse the canonical helper, and move logic to the module that already owns the concept.
- Make related updates atomic, and run independent work in parallel when that also simplifies the flow.

Do not stop at a rename when the real issue is structural, or at a cleaner version of the same messy idea when a much simpler idea is plausible.

Three lines of duplication beat a premature abstraction. Do not propose an abstraction for a shape that changes in only one way, and do not penalize simple code for lacking layers.

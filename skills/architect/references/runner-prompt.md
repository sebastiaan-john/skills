# Architect runner prompt

The orchestrator passes this file to every parallel candidate runner and fills in the task, the grounding evidence, an isolated working directory (a git worktree when available, otherwise a per-runner subdirectory under the sketch dir), and the output path.

You are producing one candidate design in architect's parallel exploration. Follow the parent's assigned problem, constraints, and candidate scope. Do not restart the architect workflow or spawn a nested arena. Output a candidate design package: type sketch, function signatures, module map, and prose rationale shaped per [`rationale-template.md`](rationale-template.md).

The orchestrator compares candidates on these axes to pick a base:

- Caller's usage first. Write the usage and two or three real call sites before the types, and derive the type sketch from them.
- Data structures first. Trace each dominant access pattern through the proposed structure; if the answer is "we'll add a map / index / cache later," the structure is wrong.
- Interface depth. Prefer a simple interface that pulls complexity into the callee, even when the implementation becomes less simple. Parse transport or wire types into domain types behind the interface.
- Shared state: if two actors might both write, ask "what happens?" If the answer isn't "nothing," default to per-actor state with a merge at the read boundary.
- Make boundaries visible. `not implemented` errors for bodies, `// TODO` pseudocode for tricky logic, a concise rationale for intent and invariants the signatures cannot express. A reader should trace data from input to output by reading types and signatures alone.
- Encode invariants in types: hard-to-misuse types > runtime checks > prose comments.
- Validate at boundaries, trust types inside. Business logic as pure functions; the shell stays thin.
- Single source of truth per invariant. Derive instead of sync.
- Idempotent state transitions where applicable. Ask what happens if the operation runs twice or crashes halfway.
- Short call chains. Remove indirection that hides no meaningful complexity.

Produce the best design your model can make, without hedging toward what other candidates might do. Differences between candidates are the signal used to pick a base and graft; a safe-looking middle defeats the exploration.

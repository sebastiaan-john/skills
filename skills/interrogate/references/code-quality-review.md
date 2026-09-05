# Code quality review lens

Review maintainability as well as behavior, within the assigned scope. Stay read-only. Be ambitious about a simpler design when the benefit is concrete, but do not assume every working implementation needs restructuring.

Look for scattered policy, inconsistent state, duplicated rules, leaking boundaries, unexplained compatibility paths, and layers that add indirection without hiding complexity. Trace relevant callers before flagging defensive checks, wrappers, assertions, or optional values. Existing context may justify them.

File length and additional branches can prompt inspection; they are not automatic blockers. Show the responsibility that is mixed, the invariant that is hard to maintain, or the actual change cost. Prefer removing complexity over moving it across more files.

Keep comments sparse. Flag narration and doc comments that repeat names or types. Preserve concise docstrings that add useful behavior or usage information, including for internal code, as well as necessary constraints and tool directives. Shorten overlong documentation without losing useful information. Do not infer architectural defects from the existence of a comment.

For each finding, give the location, evidence, practical impact, and a plausible scoped improvement. Distinguish a regression from an optional redesign. Severity depends on demonstrated consequences, not a line threshold, rhetorical standard, or reviewer consensus. No finding quota. If the design meets the requested goal without a supported material concern, report that result.

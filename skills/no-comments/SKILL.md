---
name: no-comments
description: Remove excessive comments from a specified diff or files while preserving useful docstrings, meaningful constraints, and tool directives.
---

# No comments

The user prefers sparse comments and welcomes useful function/class docstrings. Remove narration, banners, phase labels, conversation history, doc comments that repeat names or types, commented-out code, and stale claims from the requested scope. Do not document every function by habit or add explanations merely because a function is complex or has side effects.

## Review and edit

1. Establish the requested files or diff, including relevant working-tree changes. Use the actual base branch rather than assuming `main`.
2. Review nearby code before deleting a claim. Keep concise docstrings that explain useful behavior or usage beyond names and types, for both internal and public code. Preserve legal notices, necessary tool directives, and non-obvious constraints. Shorten an overlong explanation without losing useful information; delete repetition rather than rephrasing it.
3. Use an existing independent reviewer when one is already checking this diff. For a substantial dedicated comment audit, the read-only **Comment Sicko** agent can report findings through `../poteto-mode/references/harness.md`. A small cleanup can be done directly; do not require a separate agent for every comment.
4. Apply supported deletions and local wording improvements. Keep an uncertain meaningful constraint until it is disproved or replaced by a verified encoding. Do not remove a lint/type suppression without checking its effect. A newly discovered code defect is a separate finding, not permission for an architectural rewrite.
5. Run the relevant check if a directive, doctest, or other executable comment behavior changed. Ordinary prose deletion does not require a new test suite.

Report the meaningful cleanup and any unresolved constraint. A zero-change review is valid. Do not optimize for a deletion count or invoke `how`, `why`, or `architect` as automatic follow-ups.

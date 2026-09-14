### Merge conflicts

For a branch with unresolved conflicts that needs a reliable path back to a buildable state.

1. List every conflicting file from `git status` and conflict markers.
2. Resolve each with minimal, correctness-first edits. Keep both sides when both are needed; otherwise choose the variant that compiles and preserves public behavior. Do not refactor while resolving.
3. Regenerate lockfiles with the package manager rather than editing them by hand.
4. Run compile, lint, and the relevant tests. Leave no conflict markers anywhere.
5. Stage the resolved files. Do not push or tag as part of resolution.

**Reply:** files resolved, the resolution choices a reviewer would ask about, and the build and test outcome.

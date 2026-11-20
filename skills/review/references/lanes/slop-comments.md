# Slop and comments lane

Does the change read as written for this codebase, with sparse comments and useful docstrings? Compare every addition with the surrounding file's style.

## Slop

- Defensive checks or try/catch blocks on trusted internal paths.
- Casts to `any` or an equivalent used only to silence the type checker.
- Deep nesting that early returns would flatten.
- Patterns inconsistent with the file and its neighbors: naming, error style, import style, helper usage.
- Leftover debug logging, scratch files, or probe scripts committed with the change.
- Scratch checks promoted to permanent tests, tests that mirror type declarations, and tests for a deletion. Tests are sized like their neighbors.

## Comments

Flag:

- Narration of what the next lines do, section banners, and phase labels (`// Phase 1: add cards`). In a test or verify script, the assertion or log string documents the step.
- Conversation history and names that only make sense to someone who watched the change happen: "as discussed", "per review", "changed from X", "now uses Y".
- Doc comments that repeat the name or the types.
- Commented-out code.
- Stale claims. Confirm against nearby code first; an unexplained comment is not proof the constraint is false.
- An explanation that a clearer name or simpler expression would make unnecessary.

Keep:

- Concise function and class docstrings that help a caller use the code correctly, including for internal code. Input ordering, units, retry behavior, ownership, and non-obvious constraints earn their place.
- License and legal notices, and necessary tool directives.
- Explanations of a non-obvious why the code cannot show. A constraint in our own code can still be real. For a comment that guards one (`do not remove`, `keep in sync with`, `ask X before changing`), propose the cheapest type, test, or lint that enforces it as a note; the comment goes once the check exists.

A function does not need documentation because it exists, is complex, or has side effects. A comment's existence is not evidence the design is wrong.

Inspect a lint or type suppression before flagging it. Report what the directive does and any underlying defect separately; removing one can change the build.

## Prompt and docs diffs

For skill files, agent instructions, and docs, apply `~/.agents/skills/unslop/SKILL.md` and flag:

- A rule restated across files or sections, especially with different wording.
- Wording that records the change instead of the current behavior: "now", "no longer", "replaces", "new".
- Dated or provenance notes that will go stale, such as "checked on" dates.
- Emphasis that pushes instead of informs: all caps, "CRITICAL", "always" or "never" for a non-invariant.
- Sentences addressed to the file's maintainer rather than its reader, such as "this file owns X".

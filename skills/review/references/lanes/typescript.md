# TypeScript lane

Do the types express the domain, with external data parsed at the boundary and trusted after it?

Read `~/.agents/skills/typescript-best-practices/SKILL.md` and apply it to the diff. Open its `references/patterns.md` only for the patterns the diff touches.

Also check:

- Inferred types where an annotation adds nothing, and annotations that widen an inferred type.
- Functions that only wrap a cast.
- A second schema or type for a shape that already has an authoritative definition.
- Repeated validation of data that was already parsed at the boundary.
- Exhaustiveness: a `switch` or lookup over a union that silently ignores a new variant.
- `tsconfig` or lint rule changes that loosen checking.

Run the project's type check when it is cheap, and report the command and result.

# TypeScript lane

Do the types express the domain, with external data parsed at the boundary and trusted after it?

Read `~/.agents/skills/typescript-best-practices/SKILL.md` and apply it to the diff. Open its `references/patterns.md` only for the patterns the diff touches.

Also check:

- Annotations that widen an inferred type.
- Functions that only wrap a cast.
- `tsconfig` or lint rule changes that loosen checking.

Run the project's type check when it is cheap, and report the command and result.

---
name: typescript-best-practices
description: Design or review TypeScript types, boundary parsing, and APIs when type modeling is central to the change.
---

# TypeScript best practices

Prefer inferred types and the project's established sound patterns. Use types to express meaningful domain constraints, not to maximize annotation or cleverness.

- Model mutually exclusive states with discriminated unions or derive redundant state from one source. Keep ordinary optional fields when they accurately represent the domain.
- Treat external data as `unknown` until validated at its boundary. Reuse authoritative schemas and framework validation instead of creating a second shape or repeating checks internally.
- Avoid `any` and assertions that hide an unproved assumption. Prefer narrowing and `satisfies` when appropriate. `as const` and justified library-boundary assertions are not inherently defects; keep unavoidable assertions narrow and explain the actual evidence when needed.
- Distinguish semantic primitives when mixing them is a demonstrated API risk. Reuse existing branded IDs; do not brand every string or introduce a competing brand convention.
- Strengthen a type where an operation needs the invariant. A non-empty collection is useful for an operation requiring an element; ordinary collections should stay ordinary when empty is valid.
- Use exhaustive handling when every variant requires action. Derive types from authoritative definitions when it improves correctness without obscuring the interface.
- Prefer named object arguments for easily confused or numerous parameters. Simple positional arguments are fine when their meaning is clear.
- Keep side effects and state ownership visible. For React, prefer derived state and event-driven updates over unnecessary effects.

`references/patterns.md` provides examples. Use the relevant example rather than loading a second principles workflow. Verify the changed behavior and the relevant type checks; do not add permanent tests just to mirror type declarations.

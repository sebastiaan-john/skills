# End state lane

Would the code look like this if the requirement had been known from day one? Judge the change from the intended end state, not from the historical path that produced the patch. Optimize for the code that should exist, not the smallest diff from the old shape.

## Steps

1. State the intended end state in one or two sentences.
2. Search for real consumers before accepting any preserved compatibility: in-repo callers, external consumers, persisted data, URLs users bookmarked. A mode, prop, wrapper, route alias, fallback, or old API with no consumer under the intended contract should be deleted, not improved.
3. Check the shape against the final product surface. Prefer one clear component or flow over mode flags. A split is justified only by an obvious boundary such as state, layout, controls, or domain commands.
4. Check that shared rules live in one place. Feature flags, permissions, route gating, URL state, and command naming should not be duplicated across pages or hidden in view components.
5. Check that the intended flow is verified, including the deleted assumptions that affect navigation, permissions, or persisted state.

## Flag

- A new API introduced while the old one stays alive with no external consumer. Callers should migrate and the old path should go in the same change.
- Backwards compatibility with code that never shipped: an alias, signature, or data shape that existed only earlier in the same branch.
- Compatibility or migration scaffolding whose migration is finished.
- Code the change orphaned: dead branches, helpers, imports, or parameters with no remaining caller.
- Feature-flag, staged-rollout, or pre-approval ceremony nobody asked for.
- A generic framework invented for one feature.
- Half-finished features. Every control and option should earn its place.
- Names that describe implementation history ("newFoo", "fooV2", "legacyBar") instead of product intent.
- Scope that goes past what makes the final shape coherent.

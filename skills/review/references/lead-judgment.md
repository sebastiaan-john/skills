# Lead judgment

The lanes have produced their findings and edits. Filter, contextualize, and decide rather than aggregate.

## What the lanes cannot see

Each lane saw one aspect, a slice of the codebase, and a one-paragraph intent statement. It doesn't know:

- What was already tried and rejected
- What constraints exist outside the code (timeline, dependencies, migration plans)
- Which parts of the code are temporary scaffolding vs. permanent architecture
- What the next PR in the stack will address

You have the full conversation context. Use it.

## Rerun and check

For each behavior finding, rerun its command at the current revision. Keep the finding when the output shows a failure that a real caller can hit and that breaks the intent. Drop it when it arrived without a command, when the rerun does not reproduce, when the repro relies on a contrived or unreachable input that real callers cannot produce, or when the output is wrong only by a rule the intent does not hold.

For each shape removal, rerun its proof and check it meets the shape bar in `lane-brief.md`. When two removals overlap, keep the one that removes more. Write the code yourself in the codebase's style; the lane's reshape sentence points the way and is not a template. In fix mode the checks you rerun after writing are the final word: a removal that turns one red was not behavior-preserving, whatever its lane claimed.

## Merging across lanes

Lanes overlap on purpose. Structure and end state will often rewrite the same wrapper; correctness and blast radius will often prove the same contract break. Merge items that share a location and a cause into one, keep the strongest evidence, and name every lane that raised it.

When lanes conflict (structure proposes an abstraction, end state deletes the layer), decide from the intent and the shape bar, and say which way you went.

One root cause is one finding. When the same systemic issue appears in several files (a token used outside its role, a helper copied into four modules, a guard dropped from every call site), list every confirmed location in the one finding rather than one finding per occurrence. Within a severity, rank by reach: a fix in a shared component, token, or contract outranks the same symptom in one leaf.

## Status

Give every item one status by what the diff touched, not by how close the line sits to a hunk. Confirm it against the base when it matters (`git blame -L <line>,<line> <base> -- <file>`):

- **Introduced.** The change created it.
- **Regression.** The change weakened something that was correct before: a removed guard, test, cleanup, accessible name, or focus style with no equivalent replacement.
- **Pre-existing.** Present in touched code but not caused by this change.

The verdict covers introduced and regression bugs only, so a change whose only bugs are pre-existing passes.

## The cheaper fix

When fixing a proven bug, take the earliest step in this order that works:

1. **Delete.** The branch, wrapper, animation, attribute, or token that nothing needs.
2. **Use the platform or the framework.** The native element, the built-in behavior, the library feature already installed.
3. **Reuse what the project has.** The canonical helper, the existing token, the established pattern.
4. **Correct the value.** The wrong default, easing, type, or threshold, with the exact value.
5. **Add.** A new helper, token, wrapper, or check, only when steps 1 to 4 do not apply.

## Filtering shape findings

### Nitpick gravity

If every removal is a rename or a reworded comment, the code is probably fine. Say so.

### Premature abstraction

An extraction removes duplicate copies but adds a concept. Ask whether this code needs to change in a second way. If not, the abstraction is premature, and simple inline code that works wins.

### "I would have done it differently"

A finding that swaps one approach for another of the same size removes nothing. Drop it as preference.

### Missing context

Drop items that show the lane lacked context:

- Edits to unrelated code the change neither touches nor depends on. Callers, consumers, and owning modules of changed code are related.
- Edits against patterns that are consistent with the rest of the codebase (the lane just doesn't know that)
- Approaches that conflict with constraints you know about

## Verdict calibration

A good verdict is useful, not comprehensive. The user should be able to read the Bugs group, fix those, and ship with confidence. Include every proven, reachable bug, with no minimum or maximum quota, and drop pathological edge cases whose cost to handle outweighs real-world impact.

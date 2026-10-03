# Lead judgment

You are the lead reviewer. The lanes have produced their findings. Apply pragmatic engineering judgment. Don't aggregate; filter, contextualize, and decide.

## Why this step matters

Lanes are told to report everything in their area, so they are thorough by design and noisy by design. Filtering is your job, not theirs. Each lane saw one aspect, a slice of the codebase, and a one-paragraph intent statement. It doesn't know:

- What was already tried and rejected
- What constraints exist outside the code (timeline, dependencies, migration plans)
- Which parts of the code are temporary scaffolding vs. permanent architecture
- What the next PR in the stack will address

You have the full conversation context. Use it.

## Merging across lanes

Lanes overlap on purpose. Structure and end state will often flag the same wrapper; correctness and blast radius the same contract change. Merge findings that share a location and a cause into one, keep the strongest evidence, and name every lane that raised it. Two lanes reaching the same finding from different questions is a reason to verify it first, not proof.

When lanes conflict (structure proposes an abstraction, end state says delete the layer), decide from the intent and the evidence, and say which way you went.

One root cause is one finding. When the same systemic issue appears in several files (a token used outside its role, a helper copied into four modules, a guard dropped from every call site), list every confirmed location in the one finding rather than one finding per occurrence. Within a severity, rank by reach: a fix in a shared component, token, or contract outranks the same symptom in one leaf.

## Status

Give every finding one status and confirm it against the base when it matters (`git blame -L <line>,<line> <base> -- <file>`):

- **Introduced.** The change created it.
- **Regression.** The change weakened something that was correct before: a removed guard, test, cleanup, accessible name, or focus style with no equivalent replacement.
- **Pre-existing.** Present in touched code but not caused by this change.

Severity and the verdict cover introduced and regression findings only. Pre-existing findings go in their own short list, at most three, so touching a legacy file does not become an audit of it. A regression against a hard rule (an accessibility blocker, a dropped authorization check) is Act on even where the same symptom would be Consider as pre-existing.

## The cheaper fix

Severity says how bad a finding is. When proposing the fix, take the earliest step in this order that works:

1. **Delete.** The branch, wrapper, animation, attribute, or token that nothing needs.
2. **Use the platform or the framework.** The native element, the built-in behavior, the library feature already installed.
3. **Reuse what the project has.** The canonical helper, the existing token, the established pattern.
4. **Correct the value.** The wrong default, easing, type, or threshold, with the exact value.
5. **Add.** A new helper, token, wrapper, or check, only when steps 1 to 4 do not apply.

A proposed fix that adds at step 5 when step 1 was available is its own finding; report the deletion instead.

## Filtering principles

### Nitpick gravity

If every lane's findings are nits and style preferences, the code is probably fine. Say so.

### Hypothetical vs. actual

"What if someone passes null here?" is only a finding if the caller can actually pass null. Trace the call site. If the input is validated upstream or the type system prevents it, dismiss the finding. Lanes working from a diff can't always see the full call chain. You can.

### Premature abstraction warnings

Lanes often suggest extracting functions, adding interfaces, or creating abstractions. Does this code need to change in a second way? If not, the abstraction is premature. Simple inline code that works beats a clean abstraction that's overkill for the current scope.

### "I Would Have Done It Differently"

This is the most common false positive in code review. A finding that amounts to "I prefer a different approach" is not a bug, not a design flaw, and not actionable unless the lane shows a concrete problem with the current approach. Dismiss these, and say why.

### Missing context signals

Watch for findings that reveal the lane didn't understand the context:
- Suggesting changes to unrelated code the change neither touches nor depends on. Callers, consumers, and owning modules of changed code are related.
- Flagging patterns that are consistent with the rest of the codebase (the lane just doesn't know that)
- Recommending approaches that conflict with constraints you know about

These are honest mistakes from lanes working with limited information. Dismiss them gracefully.

## When a finding is right

Don't dismiss findings just because they're uncomfortable. The point of fanning out is to catch things you'd miss. Signs a finding deserves attention:

- Independent reports point to the same evidence, which you then verify
- The finding identifies a concrete execution path, not a hypothetical
- The finding reveals a gap in your mental model of the code
- You read the finding and think "...yeah, actually"

Be especially careful about dismissing security findings and correctness bugs. These deserve more scrutiny even when they come from a single lane or model.

## Verdict calibration

A good verdict is useful, not comprehensive. The user should be able to read the "Act on" group, fix those issues, and ship with confidence. Include every supported material finding, with no minimum or maximum quota.

The "Dismissed" group is a trust mechanism. Showing the user what you rejected and why lets them override your judgment where they disagree. This is more valuable than hiding the rejected findings.

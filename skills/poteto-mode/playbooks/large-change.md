### Large change

For work that matches no narrower playbook or is a cross-cutting version of one: a migration across many call sites, an ambitious multi-part change, or work the user reviews after stepping away. Design the workflow first, then run it.

1. Frame it. State the definition of done as a checkable predicate, the rough scope in units, the blockers exploration surfaced, and the rigor level. One-way doors and high blast radius get more gates; reversible low-stakes steps get fewer. Present the framing before a multi-hour run; that is the one checkpoint it earns.
2. Design the sequence. Decompose into independently landable units, riskiest unknown first. For a mechanical edit repeated across many sites, write a deterministic codemod, prove it on one representative unit, then apply it everywhere. Build the verification harness before the work, with the baseline captured from the pre-change state. Use `architect` for one-way-door design decisions and `arena` when competing candidates would settle one. Parallelize only across real seams, each worker isolated per `../references/harness.md` (Isolation). Write the phase list down; that list is what the user reviews.
3. Run each unit as an experiment. State the hypothesis, make the smallest change, measure against the predicate on the real artifact, keep it if it advanced, revert it if it did not. A verdict is verified, not verified, or inconclusive, and inconclusive is not a pass.
4. Keep the trail with `show-me-your-work`, one row per decision and per unit with evidence as links. Commit the trail when the reviewer needs it to trust the result.
5. Verify the whole against the predicate on the real product, not just the harness. Encode any recurring correction as a lint, check, or script so it cannot regress silently. Deliver through **Opening a PR**.

**Reply:** the sequence you designed, the rigor level and why, the trail path, what is verified against the predicate, and what is still open.

# Epistemics

How to calibrate and phrase confidence when evidence is historical, fragmentary, and sometimes contradictory.

## Confidence tiers

Place every claim in one tier and phrase it to match.

1. **Direct.** Something an author wrote that says why: a PR description ("fixes the bug where users with >1000 items couldn't paginate"), a ticket, a code comment ("clamp to 100 because the upstream API rejects larger values"), a design doc, a chat message from the author. Phrase it confidently ("This exists because X") and cite the source.
2. **Supported.** Several indirect pieces converge, though none states it: the PR title says "improve performance", the ticket is labeled `perf`, and the surrounding commits all touch the same hot path. Phrase it as derived ("The evidence points strongly to X: A, B, C") and cite each piece.
3. **Inferred.** A reasonable reading with nothing explicit behind it: the fix merged the same day errors appeared in the incident channel, so it was likely a hotfix. Hedge it and show the chain: "Given A and B, C seems likely because D."
4. **Speculative.** Thin evidence that other explanations fit equally well: "This might work around a since-fixed browser bug, but we found no contemporary evidence." Present it beside the competing hypotheses.
5. **Unknown.** You looked and could not find out. Name the gap concretely: the question, each source searched, the queries run, and what turned up. "We searched the tracker for A and B, read the 6 PRs touching this file since 2023, and grepped for the threshold literal; none gave a rationale" beats "we couldn't find out". An honest gap tells the user to ask a person or drop the question; a confident guess in its place gets acted on.

## Phrasing

- **Causal words** ("because", "the reason is", "was designed to", "fixes", "the team decided") claim Direct or Supported evidence. Put a citation right beside each one.
- **Hedges** ("appears to", "likely", "suggests", "is consistent with", "one reading is", "may have been") mark interpretation. Use them for Inferred and Speculative claims.
- **Dismissive words** ("obviously", "clearly", "of course", "just X for performance") hide uncertainty. Write "the evidence suggests" in place of "I think".

## Rationalization

Code that makes sense today may have been written for reasons that no longer apply, or were wrong at the time. Watch for three moves that retrofit a clean story onto messy history:

- assuming the author did the "right" thing and working backward to justify it;
- reading a consistent pattern as intentional when it may be copy-paste;
- turning absence of evidence into evidence of absence ("no one mentioned security, so it wasn't a concern").

## The user's hypothesis

Questions often embed a guess: "Why do we do it this way, I assume it's for performance?" Treat the guess as one candidate and check it independently. Confirm it with citations if the evidence supports it; otherwise say so and present what the evidence does support.

## Contradictions

When the ticket says "needed for customer X's compliance requirement" and the PR says "cleaning up tech debt", both may be true (the ticket motivated the work, the PR is the author's framing) or one may be wrong. Present both with citations and let the user make the call.

## Calibration check

Before delivering, check every claim:

1. Does it have a citation? If not, add one or demote it to Inferred or Speculative.
2. Does the phrasing match the tier? A Direct claim can say "because"; an Inferred one cannot.
3. Is the code itself being cited as evidence for its own intent? That is not evidence; remove or reclassify the claim.
4. Is every material gap disclosed, with no gap invented to fill a section?

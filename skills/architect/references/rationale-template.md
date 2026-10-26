# Rationale template

The prose that ships alongside the type sketch. One page. Sentence-case headings, no boilerplate. Replace the italic notes with actual content.

## Problem

*One paragraph. What we're trying to do, and what about the existing system or constraints makes the shape non-obvious. Name the constraints [Grounding](../SKILL.md#ground-and-sketch) surfaced (existing types to interop with, callers we can't break, invariants that crossed our boundary) so the reader sees what you saw.*

## Usage (caller's view)

*Write this first. Show the README or quickstart the consumer reads, plus two or three realistic call sites in their own code: what they import, what they call, what comes back. [Shape](#shape) is derived from this; when the two diverge, reconcile the sketch to the usage.*

## Shape

*The recommended architecture. Data structures first; then how data flows through the signatures. Name the load-bearing decisions. State which invariants are encoded in types, where validation lives, and what the system deliberately does not do. Judge interface depth explicitly: what complexity the public surface hides, what remains exposed to callers, and why the interface is no larger than needed. Explain consequential choices in terms of the problem; principle citations are optional.*

## Synthesis decision

*Include only when candidate comparison was used. Which candidate became the base and why, what was adapted from each of the others, and what was rejected and why.*

## Tradeoffs accepted

*One bullet per tradeoff the chosen shape makes. Form: "we accept X in exchange for Y." Name anything a future reader might mistake for an oversight, including things that look like premature optimization or premature simplification.*

## Alternatives considered

*Include when a real alternative influenced the decision. Name each alternative, the complexity it exposes and hides, and why it lost on interface depth rather than implementation simplicity alone. Two or three when the design space had real contenders; one when the constraints forced the answer, phrased as "this was the only viable shape because...". Skip flavors of the same shape and other runner candidates.*

## Open questions and risks

*Things the human needs to weigh in on, and risks worth flagging before implementation starts. Phrase as questions, so the human's answer is the resolution.*

## Next implementation step

*One sentence: the first thing you'd build against the sketch after synthesis (or after the requested design checkpoint).*

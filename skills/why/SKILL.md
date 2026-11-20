---
name: why
description: Investigate design rationale, regression history, or the evidence behind an implementation decision.
---

# Why

Find the evidence for why a design or behavior exists. Separate recorded intent, present-day behavior, and your own inference. A plausible explanation from code alone does not establish the author's motivation.

## Follow the evidence

1. Anchor the question in the relevant files, symbols, behavior, and time period. Read enough current code to identify what needs explaining. Use targeted `git blame` and `git log --follow` to find relevant changes.
2. Follow decision records, commit/PR references, and linked issues. Query documentation, chat, observability, or analytics only when it can resolve a concrete remaining question.
3. Expand the search when sources conflict or leave a consequential alternative unresolved. Stop when the answer has adequate support, or report the specific evidence gap when further accessible searches are unlikely to resolve it.

Use tools read-only: no contacting people, creating tickets, or changing the system during an investigation. A missing connector is a limit on the evidence, not a reason to install tools or block other progress.

## Evidence standard

- Cite the record supporting claims about intent. Label inferred rationale explicitly.
- Separate current facts from historical facts. Note when a later change invalidates an older explanation.
- Show material contradictions rather than silently choosing the convenient source.
- A search with no results means no matching evidence was found in that search. It does not prove that a decision was undocumented or that no incident occurred.
- Quote only short, necessary excerpts within the source's permitted limits. Prefer attributed paraphrases, with exact quotations clearly marked.
- State which claim is supported directly and which remains uncertain, in words rather than invented confidence scores.
- A guess embedded in the question ("I assume it's for performance?") is one candidate. Check it against the record like any other.

## Broad investigations

Delegate distinct evidence questions when the breadth warrants parallel work. Use `../poteto-mode/references/harness.md`, read-only scope, and one bounded question per investigator, each with the read tools its source needs. Write the synthesis yourself.

## Answer

Lead with the best-supported answer. Explain the relevant decision, constraints, alternatives, and changes over time. Cite sources near claims. End with unresolved evidence only when it matters to the conclusion. Size the answer to the evidence: one explicit decision record can be the whole answer.

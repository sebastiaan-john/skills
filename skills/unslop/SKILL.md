---
name: unslop
description: Cut AI tells from any writing. Must always apply.
---

# Unslop

Edit text to remove AI patterns. Scan for the patterns below and rewrite. Then reread the result and fix whatever still reads as machine-written. Preserve the meaning and match the intended tone.

## Words

1. No AI or promotional vocabulary: additionally, crucial, delve, enduring, enhance, foster, garner, groundbreaking, interplay, intricate, landscape (abstract), pivotal, renowned, showcase, stunning, tapestry (abstract), testament, underscore, vibrant.
2. Say "is" or "has", not "serves as", "stands as", "boasts", or "features".
3. Use the plain word. "Utilize" and "leverage" become "use", "facilitate" becomes "help", "in the event that" becomes "if".
4. No abstract metaphor nouns: substrate, wedge, vector, locus, nexus, primitive, harness, surface, bedrock, scaffolding, modality, paradigm, gold-plating, ratchet, endgame, north star, flywheel. Use the concrete word or the mechanism's real name.
5. No decorative metaphor, aphorism, personified code, or figurative verb where a literal phrase exists. "A dial worth turning" becomes "a parameter worth varying". Under this rule and rule 4, a word in its literal sense stays, and so does a term the project defines or the field already uses.
6. One name per thing. Repeat it.
7. Cut filler. "In order to" becomes "to". Delete "it is important to note that".
8. No stacked hedges. "Could potentially be argued that it might" becomes "may". Keep a qualification that changes the claim.
9. Cut the adverb or use a stronger verb. "Significantly improves" becomes the measured number.

## Sentences

10. Say what it does, not how it feels. Name the mechanism or the number: "a column rename fails the build", not "types that follow your schema". Cut a claim about the product that could appear unchanged in another project's docs.
11. One idea per sentence. Split a sentence the reader has to reread.
12. In prose, write whole sentences with their articles and verbs, and spell out arrows and improvised abbreviations. "Parser rejects bad date → exit 2, no write" becomes "The parser rejects a bad date, exits with code 2, and writes nothing."
13. Active voice. Name the actor unless it is unknown or does not matter.
14. No trailing "-ing" phrase that adds no fact ("highlighting...", "ensuring...").
15. No "not just X, but Y". State the point.
16. Use the natural number of items. Don't force ideas into threes.
17. No "from X to Y" unless X and Y sit on a real scale.
18. No vague attribution ("experts believe"). Name the source or delete.
19. No generic conclusion ("the future looks bright"). State specific plans or facts.
20. No chatbot phrases ("I hope this helps!", "Let me know if...") and no praise or agreement openers. Respond directly.

## Punctuation and formatting

21. No em dashes. En dashes, hyphens, and parenthetical asides standing in for one interrupt the sentence the same way. End the sentence or use a comma.
22. A colon goes before a list or an example, never mid-sentence as a connector.
23. Leave proper nouns and acronyms unbolded. No bold label and colon that restates its line ("**Performance:** Performance improved..."). A bold lead-in that ends in a period and adds new detail is fine.
24. Sentence case headings, straight quotes, no decorative emojis.

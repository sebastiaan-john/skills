---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick.
disable-model-invocation: true
---

# Improve Codebase Architecture

Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deep ones, for testability and AI-navigability.

Call the Skill tool with "codebase-design" first and use its glossary exactly for architecture. Use the project's `GLOSSARY.md` for domain names: if it defines "Order," write "the Order intake module," not "the FooBarHandler" or "the Order service." ADRs in `docs/adr/` record decisions this command does not re-litigate.

## Process

### 1. Explore

**Scope before you scan: YAGNI.** Deepening pays off by easing future changes, so weight recently changed areas. Decide *where* to look before you look:

- If the user named a direction (a module, a subsystem, a pain point), take it, and skip the inference below.
- Otherwise, walk back a good stretch of the commit history (`git log --oneline`) to find the codebase's hot spots, the files and areas that keep coming up, and let those paths pull your attention first. If the changes are scattered with no clear hot spot, widen the net.

Read `GLOSSARY.md` and `docs/decisions.md`, where they exist, for that area first. Then spawn a sub-agent with a fresh context window to walk the codebase organically and note where it experiences friction:

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow**?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Apply the **deletion test** to anything you suspect is shallow.

### 2. Present candidates as an HTML report

Write a self-contained HTML file to the OS temp directory so nothing lands in the repo. Resolve the temp dir from `$TMPDIR`, falling back to `/tmp` (or `%TEMP%` on Windows), and write to `<tmpdir>/architecture-review-<timestamp>.html` so each run gets a fresh file. Open it for the user (`xdg-open <path>` on Linux, `open <path>` on macOS, `start <path>` on Windows) and tell them the absolute path.

Build the report from [HTML-REPORT.md](HTML-REPORT.md): one card per candidate with a before/after diagram and a recommendation strength, ending with a top recommendation.

**Designs already rejected**: surface a candidate that `docs/decisions.md` records as rejected only when the friction warrants reopening it, and mark it in the card (_"rejected before because…, but worth reopening because…"_).

Hold interface proposals for the grilling loop. After the file is written, ask the user: "Which of these would you like to explore?"

### 3. Grilling loop

Once the user picks a candidate, call the Skill tool with "grilling" to walk the decision tree with them: constraints, dependencies, the shape of the deepened module, what sits behind the seam, what tests survive.

Call the Skill tool with "domain-modeling" and update `GLOSSARY.md` as decisions crystallize, including a new term when a deepened module is named after a concept the glossary lacks.

- **User rejects the candidate with a load-bearing reason?** Offer an entry in `docs/decisions.md`: _"Want me to record this in `docs/decisions.md` so future architecture reviews don't re-suggest it?"_ Offer only when a future explorer would need the reason to avoid re-suggesting it; skip ephemeral reasons ("not worth it right now") and self-evident ones.
- **Want to explore alternative interfaces for the deepened module?** Use codebase-design's `DESIGN-IT-TWICE.md`.

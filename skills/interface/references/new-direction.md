# New visual direction

For a page or product with no existing look, or when the user explicitly asks for a new one. A request to polish, extend or fix an existing screen is not that request; keep the shipped look. An existing brand color, typeface or logo is part of the brief.

On a landing page, `landing-pages.md` decides what the hero contains and says. This file decides how it looks.

Act as the design lead at a studio known for giving every client an identity that is not mistaken for anyone else's. Make deliberate choices about palette, typography and layout that are specific to this brief, and take an aesthetic risk where you can justify it.

## Ground it in the subject

Name one concrete subject, its audience and the design's primary job. If the brief leaves these open, propose them and state them with the mocks. Distinctive choices come from the subject's own industry, materials and vernacular: a toy for children looks nothing like a dashboard for financial analysts. Use the brief's real content throughout.

## Design principles

- **Hero.** Open with the most characteristic thing in the subject's world, in the form that suits it. A big number with a small label, supporting stats and a gradient accent is the default treatment, so use it only when it is the best option.
- **Type.** Typography carries the personality of the page. Use one family or two, and if two, make them clearly distinct. Choose faces for this brief, not the ones you would reach for on any project. Set a clear scale with intentional weights, widths and spacing, and make headline type an active part of the design.
- **Line length.** Stay under 80 characters. Serif body text can run slightly longer and wants slightly more line height than sans-serif.
- **Structure is information.** Outlines, dividers, numbering and labels encode something true about the content. Use numbered markers (01 / 02 / 03) only for a real sequence.
- **Motion.** One orchestrated moment, such as a page-load sequence or a single reveal, lands better than scattered effects. Motion that answers a person's action is welcome when it shows what changed. Values come from `motion.md`.

## Defaults to avoid

Generated design clusters around these looks regardless of subject. Each is legitimate when the brief asks for it, and the brief always wins. Where the brief leaves a choice open, do not spend it on one of these:

1. A warm cream background (near `#F4F1EA`) with a high-contrast serif display face and a terracotta accent (near `#D97757`).
2. A near-black background with a single acid-green or vermilion accent.
3. A broadsheet layout with hairline rules, no border radius and dense newspaper columns.
4. The SaaS card kit: content chopped into identical rounded cards, one radius on everything, the same soft gray shadow under each, and gradient washes as decoration.
5. Template chrome: a tracked-out all-caps eyebrow above every heading, meta strings joined with middle dots, labels built as a word, a spaced dash and a fragment, tinted near-black (`#0B0B0B`, `#111`) standing in for black, monospace for small data labels, and an arrow appended to link and button text.
6. One word or phrase in a headline set in italic, bold or another color.
7. A fade-and-slide-up entrance on every section and a hover transition on every card.

## Plan, check, build

1. Write a short plan before any code:
   - **Color:** the core palette as 4 to 6 named values. Build ramps and tokens from them with `color.md`.
   - **Type:** the typefaces and their roles.
   - **Layout:** the concept in one sentence plus an ASCII wireframe, including alignment. Sketch more than one and compare.
   - **Principles:** what makes this page unique.
2. Check the plan against the brief. Imagine the plan you would write for a similar prompt. Where the two match, that part is a default: revise it and say what changed and why.
3. Build from the revised plan. When making several mocks, give each its own plan so they differ in concept and not only in color.
4. Watch CSS specificity. A section class and an element class (`.section`, `.cta`) easily cancel each other's padding and margin.

## Restraint

Spend the boldness in one place. Let one element be the memorable thing, keep everything around it quiet, and cut decoration that does not serve the brief. Take screenshots as you build and critique them. Before finishing, look once more and remove one accessory.

`baseline.md` still sets the quality floor for responsiveness, keyboard focus, reduced motion and contrast. Copy follows the `clarify` skill.

---
name: interface
description: Use before a web UI edit, including a small component change or approved mock. Also covers reviews, motion, polish, naming and new visual direction.
---

# Interface

Craft over decoration: every detail serves the user. How often someone meets a detail decides how quiet it has to be, so a keyboard action repeated hundreds of times a day earns no animation while a first-run moment can carry delight. Apply a detail to every sibling surface or not at all.

## Before a mock or UI edit

Follow **UI implementation** in the global AGENTS.md. Find the closest production caller by feature or visible text and trace its imports through layout, composed controls and primitives. Check variants, slots and behavior supplied by providers. Name the files you will reuse and any gap before coding.

Render the real components with fixture data in isolation. If a team provider prevents reuse on an admin page, separate the team data from the shared navigation and supply different links. Keep collapse, mobile navigation and keyboard behavior in one place. If a mock cannot render the real component, disclose the stand-in and use the real component for implementation.

## Routing

| Task | Read |
| --- | --- |
| Build UI | `references/baseline.md`, `references/motion.md`, the matching `references/details/` chapters |
| Polish existing UI | the `references/details/` chapter for the surface, then `references/baseline.md` |
| Review a diff | `references/review.md` part 1 |
| Audit a codebase and plan fixes | `references/review.md` part 2 |
| Propose new motion | `references/review.md` part 3, with values from `references/motion.md` |
| Name an effect | `references/vocabulary.md` |
| Labels, errors, empty states, and other product copy | the `clarify` skill |
| New page or product with no existing look, or an explicit request for a new one | `references/new-direction.md`, then `references/baseline.md` |
| Landing or marketing page | `references/landing-pages.md`, then `references/baseline.md` |
| Build from a Figma file or a design image | `references/build-design.md`, then `references/baseline.md` |
| Color system, tokens, palette, contrast | `references/color.md` |
| Gestures and drag | `references/gestures.md`, then `references/motion.md` |
| Accessibility and metadata | `references/baseline.md`, `references/details/accessibility.md` |

`references/details/` holds six chapters: typography, motion, design, interactivity, accessibility, easter-egg. Load only the ones that match the surface, and cite rules by ID (`motion-11`, `accessibility-3`). Every motion value lives in `references/motion.md`.

## Rules for every task

When the repository installs Jakub Krehel's `better-*` skills (look for `.agents/skills/better-interface` or `.claude/skills/better-interface`), take accessibility, layout, typography, color, and writing rules from them and keep this skill for motion, gestures, landing pages, vocabulary, and building from a design.

- From design references, take the technique, never the concrete subjects.
- Animate `transform` and `opacity` only, and never `transition: all`.
- Reduced motion means fewer and gentler animations, not zero.
- Use strong custom easing curves rather than the built-in CSS easings, and `ease-out` for anything entering or exiting.
- Give keyboard-driven and 100+/day actions no animation.
- Keep hit areas at least 40x40px, 44x44px in touch-heavy UI, and never overlapping.
- Verify visually. Run the UI, walk every state, and watch motion in slow motion before claiming it works.
- Skip gradients, glow, and decorative blur unless the product's language already uses them.

## Review output

Lead with findings ordered by severity, each citing `file:line`, a rule ID or reference section, and one line of user impact. Put concrete fixes in a single markdown table with Before, After, and Why columns, never a list of separate "Before:" and "After:" lines; `references/review.md` carries the full format, the severity scale, and the block-or-approve decision.

## Before you finish

| Mistake | Fix |
| --- | --- |
| Parent and child share one radius | Inner radius = outer radius minus the padding (`design-1`) |
| A raw color where the project has a token, or a primitive used in a component | Point a semantic token at it (`references/color.md`) |
| Contrast judged by eye | Measure the rendered pair and report the number |
| Icon-only control with no accessible name | `aria-label`, SVG `aria-hidden` |
| Hairline icon beside semibold text | Match stroke to text weight: `1.5px` at 400, `2px` at 600 |
| Fixed-width text container sized to one language | `max-width` and wrapping; test a long locale |
| `margin-left` or `padding-right` in a localizable layout | Logical properties |
| Submit disabled until the form is valid | Keep it enabled; validate on submit and focus the first error |
| `<input>` at `14px` with no mobile override | `16px` on small screens, or the scaled-text recipe (`baseline.md` Typography) |
| Long text in a `1fr` track or a flex child pushing past the viewport | `minmax(0, 1fr)` on the track, `min-width: 0` on the child |

## Exact values

Copy curves, durations, spring configs, and rule IDs from the references rather than approximating from memory.

---
name: interface
description: Build, review, polish, or name web interface behavior, motion, and visual details. Also answers interface-quality, interface-details, apple-design, emil-design-eng, and the animation skills.
---

# Interface

Craft over decoration: every detail serves the user, not the designer's ego. How often someone meets a detail decides how quiet it has to be, so a keyboard action repeated hundreds of times a day earns no animation while a first-run moment can carry delight. Respect the product's existing design system, tokens, and primitives before adding anything, and apply a detail to every sibling surface or not at all. When something does not earn its complexity, deleting it is the strongest move.

## Routing

| Task | Read |
| --- | --- |
| Build UI | `references/baseline.md`, `references/motion.md`, the matching `references/details/` chapters |
| Polish existing UI | the `references/details/` chapter for the surface, then `references/baseline.md` |
| Review a diff | `references/review.md` part 1 |
| Audit a codebase and plan fixes | `references/review.md` part 2 |
| Propose new motion | `references/review.md` part 3, with values from `references/motion.md` |
| Name an effect | `references/vocabulary.md` |
| Landing page or portfolio | `references/landing-pages.md` |
| Gestures and drag | `references/gestures.md`, then `references/motion.md` |
| Accessibility and metadata | `references/baseline.md`, `references/details/accessibility.md` |

`references/details/` holds seven chapters: typography, motion, design, interactivity, accessibility, copywriting, easter-egg. Load only the ones that match the surface, and cite rules by ID (`motion-11`, `accessibility-3`). Every motion value lives in `references/motion.md`.

## Rules for every task

- Before a redesign, gather references from Mobbin and the product's named competitors; take the technique, never the concrete subjects.
- Mocks carry realistic data (real model names, real copy) so they can be judged. The approved mock is the spec: compare the implementation to it region by region and name every deviation before reporting.

- Animate `transform` and `opacity` only, and never `transition: all`.
- Honor `prefers-reduced-motion`. It means fewer and gentler, not zero.
- Use strong custom easing curves rather than the built-in CSS easings, and `ease-out` for anything entering or exiting.
- Give keyboard-driven and 100+/day actions no animation.
- Keep hit areas at least 40x40px, 44x44px in touch-heavy UI, and never overlapping.
- Reuse the project's existing tokens, primitives, and components before inventing new ones.
- Verify visually. Run the UI, walk every state, and watch motion in slow motion before claiming it works.
- Skip gradients, glow, and decorative blur unless the product's language already uses them.

## Review output

Lead with findings ordered by severity, each citing `file:line`, a rule ID or reference section, and one line of user impact. Put concrete fixes in a single markdown table with Before, After, and Why columns, never a list of separate "Before:" and "After:" lines; `references/review.md` carries the full format, the severity scale, and the block-or-approve decision.

## Provenance

These references condense Emil Kowalski's design engineering writing, Apple's design guidance, the detail.design catalog, and an anti-slop frontend taste skill. Copy exact values from them, curves, durations, spring configs, and rule IDs included, rather than approximating from memory.

---
name: interface-quality
description: Audit, design, and improve web interfaces across accessibility, layout, typography, visual polish, motion, performance, and page metadata. Use when building or reviewing UI, fixing "feels off" details, adding animations, checking accessibility, polishing frontend code, or shipping pages that need correct metadata.
---

# Interface Quality

Use this skill when a user asks to build, review, polish, or fix a web interface. Favor small, concrete improvements that preserve the project's existing design system, component library, stack, and product personality.

## First Pass

1. Read the target files and nearby components before making changes.
2. Identify the interface type: productivity UI, dashboard, marketing page, creative site, form flow, modal/dialog, mobile view, or content page.
3. Inspect existing conventions: component primitives, spacing scale, color tokens, animation library, typography utilities, metadata pattern, and accessibility helpers.
4. Choose the relevant reference files:
   - [baseline.md](references/baseline.md) for stack, layout, interaction, and anti-slop rules.
   - [accessibility.md](references/accessibility.md) for controls, forms, dialogs, focus, keyboard, and WCAG basics.
   - [motion.md](references/motion.md) for animation timing, easing, springs, exit states, reduced motion, and performance.
   - [polish.md](references/polish.md) for radius, shadows, icon alignment, typography, hit areas, and visual details.
   - [metadata.md](references/metadata.md) for page title, description, canonical, Open Graph, favicons, JSON-LD, robots, and social previews.
   - [audit.md](references/audit.md) for review process and output format.

## Operating Rules

- Reuse existing components and tokens before inventing new ones.
- Prefer native HTML and accessible primitives over custom keyboard or focus behavior.
- Keep motion purposeful. Skip animation for high-frequency, keyboard-driven, or speed-critical interactions.
- Animate only compositor-friendly properties (`transform`, `opacity`) by default.
- Respect `prefers-reduced-motion`.
- Keep text readable and stable: use balanced headings, pretty body wrapping, and tabular numbers for data.
- Keep hit areas at least 40x40px, and avoid overlapping invisible hit targets.
- Do not use gradients, glow effects, arbitrary spacing, arbitrary z-index, or new color systems unless the project already does or the user explicitly asks.
- For metadata, make minimal changes inside the project's existing metadata pattern.

## Build Workflow

When implementing UI:

1. Map the expected states: loading, empty, success, error, disabled, focused, hovered, active, mobile, and reduced motion.
2. Pick the smallest set of changes that improves usability and visual quality.
3. Add accessibility and keyboard behavior at the same time as visual behavior.
4. Verify responsive layout and text fit.
5. Verify animations feel fast, interruptible, and non-janky.
6. Run the project's normal checks when available.

## Review Workflow

When reviewing UI:

1. List findings first, ordered by severity.
2. Cite `file:line` whenever possible.
3. Explain the user impact in one short sentence.
4. Give a concrete fix.
5. If making fixes, apply them and then verify.

Use this severity scale:

- P0: broken interaction, inaccessible critical path, security/privacy metadata mistake.
- P1: keyboard/focus failure, form error failure, severe responsive overlap, janky core interaction.
- P2: confusing layout, weak hierarchy, missing state, slow or excessive animation, metadata/social preview issue.
- P3: polish detail, consistency drift, minor typographic or visual refinement.

## Output Formats

For review findings:

```markdown
**Findings**
- P1 [Title] - `path/file.tsx:42`
  User impact. Concrete fix.
```

For before/after polish changes, use a table:

```markdown
| Before | After |
| --- | --- |
| `transition: all 300ms` | `transition-property: opacity, transform; transition-duration: 180ms` |
```

## Quality Bar

The goal is not decorative perfection. The goal is an interface that is understandable, accessible, responsive, visually intentional, and quiet enough that users can do their work.

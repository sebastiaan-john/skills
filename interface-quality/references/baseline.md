# Baseline Rules

## Stack And Components

- Use the project's existing component primitives first.
- Use accessible primitives for menus, dialogs, comboboxes, tabs, popovers, and tooltips.
- Do not mix primitive systems within the same interaction surface.
- Add `aria-label` to icon-only buttons.
- Do not rebuild keyboard or focus behavior by hand unless explicitly requested.
- In Tailwind projects, prefer default tokens and existing custom tokens over arbitrary values.
- Use the local `cn`/class merge helper when the project has one.

## Interaction

- Use confirmation dialogs only for destructive, expensive, or irreversible actions.
- Show errors next to the action or field that caused them.
- Do not rely on toasts as the only critical feedback.
- Use structural skeletons for loading states when layout is known.
- Give empty states one clear next action.
- Do not block paste in inputs or textareas.
- Prefer `h-dvh` over `h-screen` for full-height mobile surfaces.
- Respect safe-area insets for fixed mobile UI.

## Layout

- Use stable dimensions for toolbars, icon buttons, counters, grids, tiles, and fixed-format controls.
- Avoid arbitrary `z-index`; use an existing scale or define a small local one.
- Use `size-*` utilities for square elements where available.
- Prevent text overlap at all supported viewport sizes.
- Use familiar patterns unless the product personality genuinely calls for novelty.

## Typography

- Use `text-wrap: balance` for headings.
- Use `text-wrap: pretty` for prose/body copy.
- Use tabular numbers for counters, timers, prices, metrics, and tables.
- Avoid changing letter spacing unless the project has a convention for it.
- Use truncation or line clamps in dense repeated UI.

## Visual Design

- Avoid gradients, glow effects, and decorative blur as primary affordances unless already part of the product language.
- Limit accent colors to one main accent per view.
- Use existing theme tokens before adding colors.
- Prefer semi-transparent borders and layered shadows over hard, heavy outlines.
- Preserve a clear visual hierarchy: primary action, secondary action, passive information.

## Performance

- Avoid `useEffect` for state that can be derived during render.
- Avoid layout thrash: batch reads before writes.
- Avoid large `blur()` or `backdrop-filter` surfaces.
- Avoid `will-change` except during known active compositor animations.

# Baseline

The rules that hold for any web interface: stack, layout, typography, visual design, accessibility, and page metadata. Motion values live in [motion.md](motion.md). Individual polish details live in [details/](details/), and this file does not repeat them.

## Building UI

1. Read the target files and nearby components first. Identify the interface type: productivity UI, dashboard, marketing page, creative site, form flow, modal or dialog, mobile view, content page.
2. Inspect existing conventions before writing anything: component primitives, spacing scale, color tokens, animation library, typography utilities, metadata pattern, accessibility helpers.
3. Map the expected states: loading, empty, success, error, disabled, focused, hovered, active, mobile, and reduced motion.
4. Pick the smallest set of changes that improves usability and visual quality.
5. Add accessibility and keyboard behavior at the same time as visual behavior, not afterwards.
6. Verify responsive layout and text fit, then verify that animations feel fast, interruptible, and free of jank.
7. Run the project's normal checks when available.

The goal is not decorative perfection. The goal is an interface that is understandable, accessible, responsive, visually intentional, and quiet enough that users can do their work.

## Stack and components

- Use the project's existing component primitives first.
- Use accessible primitives for menus, dialogs, comboboxes, tabs, popovers, and tooltips.
- Do not mix primitive systems within the same interaction surface.
- Add `aria-label` to icon-only buttons.
- Do not rebuild keyboard or focus behavior by hand unless explicitly requested.
- In Tailwind projects, prefer default tokens and existing custom tokens over arbitrary values.
- Use the local `cn` or class-merge helper when the project has one.

## Interaction

- Use confirmation dialogs only for destructive, expensive, or irreversible actions.
- Show errors next to the action or field that caused them.
- Do not rely on toasts as the only critical feedback.
- Use structural skeletons for loading states when the layout is known, and keep the layout stable so nothing jumps when content arrives.
- Give empty states one clear next action, and say what is absent.
- Close the loop on success states.
- Buttons need clear hover, focus, active, disabled, and loading states.
- Do not block paste in inputs or textareas.
- Prefer `h-dvh` over `h-screen` for full-height mobile surfaces, and respect safe-area insets for fixed mobile UI.

## Layout

- Use stable dimensions for toolbars, icon buttons, counters, grids, tiles, and fixed-format controls.
- Avoid arbitrary `z-index`. Use an existing scale or define a small local one.
- Use `size-*` utilities for square elements where available.
- Prevent text overlap at all supported viewport sizes.
- Use familiar patterns unless the product personality genuinely calls for novelty.
- When nesting rounded surfaces, derive the inner radius from the outer radius and the padding (`details/design.md` rule design-1). Once the padding passes roughly 24px, treat the layers as separate surfaces and choose each radius independently.

## Optical alignment

Align visually, not only mathematically. Blur or squint at the layout to confirm (`details/design.md` rule design-2).

- Text-plus-icon buttons usually need slightly less padding on the icon side. A good starting point is `icon-side padding = text-side padding - 2px`.
- Play icons usually need a small right shift, because triangles are visually left-heavy.
- Asymmetric icons such as stars, arrows, and carets may need an SVG or viewBox adjustment rather than a component-level margin.
- Toolbar icons should share size, stroke width, and optical center.

```tsx
<button className="flex items-center gap-2 pl-4 pr-3.5">
  <span>Continue</span>
  <ArrowRightIcon />
</button>
```

## Typography

- Use `text-wrap: balance` for headings and short titles, where even line distribution matters. It is meant for short blocks, not long prose.
- Use `text-wrap: pretty` for short-to-medium paragraphs, descriptions, captions, list items, and card text. Skip it for very long text and for code or preformatted content.
- Use tabular numbers for any number that changes, aligns in a column, or participates in comparison: counters, timers, updating prices, table numeric columns, scoreboards, dashboards, animated numbers. Do not use them for phone numbers, zip codes, decorative numerals, or version numbers.
- Use truncation or line clamps in dense repeated UI, and keep the load-bearing segment (`details/typography.md` rules typography-2 and typography-3).
- Apply font smoothing once at the root when it fits the project (`<html className="antialiased">`).

Type sizing, tracking, and leading:

- **Tracking is size-specific. Never one value for all sizes.** Large display text wants negative tracking, because letters read too far apart as they grow. Small text wants slightly positive tracking for legibility. Tighten headings (about `-0.02em`) and leave body near `0`. A single fixed `letter-spacing` across the scale is wrong somewhere. Beyond that, do not change letter spacing unless the project has a convention for it.
- **Leading tracks size inversely.** Tight on large headings, looser on body copy. Increase it for scripts with tall ascenders and descenders, and tighten it for dense, information-heavy UI.
- **Build hierarchy from weight, size, and leading as a set**, not from size alone. Weight adds presence without taking more space.
- **Respect the user's text-size setting.** Scale layout with the text, using `rem` or `em` spacing rather than fixed pixels, so a larger font does not break the layout.
- **Default to the platform system font** before a custom face. It already ships optical sizing, tracking tables, and legibility tuning. Override only with a reason.

```css
:root { font: 100%/1.5 system-ui, sans-serif; }

.display {
  font-size: clamp(2rem, 5vw, 4rem);
  line-height: 1.05;        /* tight leading for large text */
  letter-spacing: -0.02em;  /* negative tracking as it grows */
  font-optical-sizing: auto;
}
```

## Visual design

- Avoid gradients, glow effects, and decorative blur as primary affordances unless they are already part of the product language.
- Limit accent colors to one main accent per view, and use existing theme tokens before adding colors.
- Preserve a clear visual hierarchy: primary action, secondary action, passive information.

### Shadows, borders, and depth

For cards, buttons, menus, and elevated containers, prefer subtle layered shadows or shadow-rings over hard borders when the border is acting as depth. Keep real borders for dividers, table cells, form inputs, and dense separators, where the border is structural.

```css
--shadow-border:
  0 0 0 1px rgba(0, 0, 0, 0.06),
  0 1px 2px -1px rgba(0, 0, 0, 0.06),
  0 2px 4px 0 rgba(0, 0, 0, 0.04);

--shadow-border-hover:
  0 0 0 1px rgba(0, 0, 0, 0.08),
  0 1px 2px -1px rgba(0, 0, 0, 0.08),
  0 2px 4px 0 rgba(0, 0, 0, 0.06);
```

In dark mode a single soft white ring often works better than layered dark shadows:

```css
--shadow-border: 0 0 0 1px rgba(255, 255, 255, 0.08);
--shadow-border-hover: 0 0 0 1px rgba(255, 255, 255, 0.13);
```

- Shadows share one light direction.
- Avoid pure black shadows. Use translucent neutral colors.
- Animate shadow changes with `transition-property: box-shadow`, or through pseudo-element opacity.
- Do not replace structural dividers with shadows.

### Image edges

Images need a subtle inset edge so they sit cleanly on varied backgrounds (`details/design.md` rule design-3). Use `outline` rather than `border` so layout size does not change, and keep the color neutral black or white rather than a palette tint: `rgba(0, 0, 0, 0.1)` in light mode, `rgba(255, 255, 255, 0.1)` in dark mode.

```tsx
<img className="outline outline-1 -outline-offset-1 outline-black/10 dark:outline-white/10" src={src} alt={alt} />
```

### Hit areas

Interactive elements need at least a 40x40px hit area, and 44x44px in touch-heavy UI. The WCAG floor is 44px on mobile and 24px on desktop (2.5.5 and 2.5.8). Extend the target with padding or a pseudo-element rather than enlarging the glyph (`details/accessibility.md` rule accessibility-7). Never let invisible hit areas overlap.

## Accessibility

Prefer native HTML first. Add ARIA only when native semantics cannot express the interaction. Focus rings, keyboard reachability, link text, label binding, touch targets, and reduced motion are covered in `details/accessibility.md` rules accessibility-1, 3, 7, 11, and 12, and in [motion.md](motion.md).

### Critical checks

- Every interactive control has an accessible name.
- Icon-only buttons use `aria-label` or `aria-labelledby`. Decorative icons use `aria-hidden`.
- Inputs, selects, and textareas are labeled.
- Focus is visible and restored after a modal or dialog closes.
- Dialogs trap focus, set initial focus, and close with Escape when appropriate.
- Do not use `tabindex` greater than `0`.
- Do not use `div` or `span` as a button when a native `button` works.

### Forms

- Field errors are linked with `aria-describedby`, and invalid fields set `aria-invalid`.
- Required fields are announced, and helper text is associated with the field.
- Disabled submit actions explain what must happen before submission.
- Critical form errors use `aria-live` or equivalent status messaging.

```html
<input id="email" aria-describedby="email-error" aria-invalid="true" />
<p id="email-error">Enter a valid email address.</p>
```

### States and feedback

- Loading regions expose useful status when the wait is meaningful.
- Expandable controls use `aria-expanded` and `aria-controls`.
- Hover-only content has a keyboard path.
- Disabled states do not rely on color alone.
- Contrast is sufficient for text, icons, focus rings, and controls.

### Media

- Meaningful images have useful alt text. Decorative images use empty alt text or are hidden.
- Video with speech has captions when relevant.
- Avoid autoplaying media with sound.

### Boundaries

Do not add ARIA that conflicts with native semantics. Do not migrate UI libraries unless requested. Prefer focused fixes over broad rewrites.

## Performance

- Avoid `useEffect` for state that can be derived during render.
- Avoid layout thrash: batch reads before writes.
- Avoid large `blur()` or `backdrop-filter` surfaces.

## Metadata

Use this when shipping pages, marketing routes, content pages, shareable links, or public app screens. Identify the page's existing metadata pattern first, fix critical duplication and indexing mistakes before anything else, keep metadata deterministic and stable, and keep changes scoped to metadata unless the user asks for broader SEO work.

### Required basics

- Every public page has a readable title.
- Shareable and searchable pages have a useful plain-text meta description.
- Canonical URLs point at the preferred URL, and title, description, canonical, and `og:url` all agree.
- `noindex` is used only for private, duplicate, preview, staging, or non-public pages, and robots metadata matches actual access intent.

### Social cards

- Shareable pages set Open Graph title, description, image, and URL.
- Open Graph and Twitter images use absolute URLs, have stable dimensions and aspect ratio, and are PNG or JPEG (`details/design.md` rule design-11).
- `twitter:card` is set appropriately, usually `summary_large_image`.

### Icons and app metadata

- Include at least one browser favicon, plus light and dark variants where the icon would clash (`details/design.md` rule design-9).
- Include an Apple touch icon when relevant, and validate the manifest when one is used.
- Set `theme-color` intentionally (`details/design.md` rule design-8).
- Use stable, cacheable icon paths.

### Structured data and localization

- Add JSON-LD only when it maps to real rendered page content. Do not invent ratings, reviews, prices, or organization details. Keep it valid and escaped, and prefer one structured data block per page.
- Set `html lang` correctly, and `og:locale` when localized content exists.
- Add hreflang alternates only for real pages, and canonicalize localized pages per locale.

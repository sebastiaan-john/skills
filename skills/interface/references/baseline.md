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
- A muted decorative video loop plays on its own and rests on its first frame under reduced motion. It gets no per-tile pause control; a muted loop is not timed content the user needs. Start playback from a mount-time `play()` when the decision depends on client-only state such as the reduced-motion query, because an `autoplay` attribute set after hydration misses the browser's ready-state check. A hover-to-play replacement needs a touch path, since `:hover` never fires on touch.
- Loading indicators spin, hold still under reduced motion, and announce through a status region. A `loading` button swaps its leading icon for the spinner and sets `aria-busy`.

## Layout

- Use stable dimensions for toolbars, icon buttons, counters, grids, tiles, and fixed-format controls.
- Avoid arbitrary `z-index`. Use an existing scale or define a small local one.
- Use `size-*` utilities for square elements where available.
- Prevent text overlap at all supported viewport sizes.
- Use familiar patterns unless the product personality genuinely calls for novelty.
- When nesting rounded surfaces, derive the inner radius from the outer radius and the padding (`details/design.md` rule design-1). Once the padding passes roughly 24px, treat the layers as separate surfaces and choose each radius independently.
- Group with space before shapes, and shapes before separator lines. The gap between groups is at least twice the gap within one (`8px` inside, `16px` or more between), or the grouping reads as noise.
- Give every control a visual signal a static element lacks: a background, a border, an underline, or a consistent control zone. A control styled like the text beside it is invisible, and a badge shaped like the buttons beside it collects dead clicks.
- Use logical properties (`padding-inline-start`, `margin-inline-end`, `inset-inline`) for anything direction-dependent, and think in leading and trailing rather than left and right. Reserve physical sides for physical geometry.
- Translated strings grow, and short ones grow most, so a one-word button label is the riskiest text on the screen. No fixed width or height on a text container; let rows wrap.
- Hidden content needs a cue: let the next item peek `16px` to `32px` past a scroll edge or show a disclosure control.
- Breakpoints come from where the content stops fitting, not from device presets. Prefer container queries for component-level adaptation.
- A grid track or flex child refuses to shrink below its content's minimum width, so a long word or a wide table pushes the layout past the viewport. Use `minmax(0, 1fr)` on the track and `min-width: 0` on the flex child.
- `width: 100%`, never `100vw`, which includes the scrollbar and scrolls horizontally on desktop.
- `container-type: inline-size` adds size containment. On a shrink-to-fit box (a flex item with no width, an inline-block, an absolutely positioned element) the container collapses to zero, so give it a definite width.
- `env(safe-area-inset-*)` resolves to `0` unless the viewport meta includes `viewport-fit=cover`. The insets are physical, so a floating control pairs each physical side with its own inset and overrides it under `[dir="rtl"]`.
- Sticky headers get `scroll-padding-block-start` equal to their height on the scroller, so anchor targets and focused elements never land under them (WCAG 2.4.11). A sticky footer or banner needs `scroll-padding-block-end` the same way.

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
- Use the CSS property when one exists: `font-weight: 650` over `font-variation-settings: "wght" 650`, `font-variant-numeric: tabular-nums` over `font-feature-settings: "tnum"`. Properties keep working when a non-variable fallback renders; reserve raw tags for custom axes.
- Load the weights and styles the design uses. Browsers synthesize a missing bold or italic and distort the face. `font-synthesis: none` turns that off, but only set it after checking every required emphasis form still renders distinctly.
- Cap long-form measure around 60 to 75 characters per line.
- Below `18px`, stay at weight `400` or heavier. Weights under `300` are display-only at `28px` and up.
- Unitless line-height, around `1.1` for headings and `1.5` to `1.6` for body. Anything that wraps to three or more lines needs at least `1.4`.
- Inputs render at `16px` on mobile, or iOS Safari zooms the page on focus. Either size up on small screens (`text-base sm:text-sm`), or keep `font-size: 16px` and scale the text down with `transform` inside a wrapper that draws the field's surface and focus ring. The two look different, so ask which the design wants.
- Set `font-size` in `rem` so the reader's browser font size still applies. Long-form body starts at `16px`; inputs and menus at `14px`, captions at `13px`, and rarely below `12px`.
- A multi-line clamp needs `display: -webkit-box` and `-webkit-box-orient: vertical` beside `-webkit-line-clamp`. Tailwind's `line-clamp-*` emits all three.
- Rendered text uses typographic characters: curly quotes, an en dash for ranges, the `…` character, and a non-breaking space between a value and its unit. Code keeps straight quotes.
- Set `lang` and `dir` on the document and wherever either changes. Wrap a mixed-direction value (a name, number, or URL inside RTL text) in `<bdi>`, and never reorder digits by hand.
- `user-select: none` belongs on drag and gesture surfaces only, never on a layout root or because a button label can be highlighted.

Type sizing, tracking, and leading:

- **Tracking is size-specific. Never one value for all sizes.** Large display text wants negative tracking, because letters read too far apart as they grow. Small text wants slightly positive tracking for legibility. Tighten headings (about `-0.02em`) and leave body near `0`. A single fixed `letter-spacing` across the scale is wrong somewhere. Beyond that, do not change letter spacing unless the project has a convention for it.
- **Leading tracks size inversely.** Tight on large headings, looser on body copy. Increase it for scripts with tall ascenders and descenders, and tighten it for dense, information-heavy UI.
- **Build hierarchy from weight, size, and leading as a set**, not from size alone. Weight adds presence without taking more space.
- **Respect the user's text-size setting.** Scale layout with the text, using `rem` or `em` spacing rather than fixed pixels, so a larger font does not break the layout.
- **In product UI, default to the platform system font** before a custom face. It already ships optical sizing, tracking tables, and legibility tuning. Override only with a reason. For a new visual direction, `new-direction.md` picks the typefaces.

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

For cards, buttons, menus, and elevated containers, prefer subtle layered shadows or shadow-rings over hard borders when the border is acting as depth. Keep real borders for dividers, table cells, form inputs (whose boundary needs 3:1 non-text contrast), and dense separators, where the border is structural.

Forced-colors mode removes every `box-shadow`. Keep `border: 1px solid transparent` under a shadow ring so that mode still draws an edge and the box keeps the size of the border it replaced.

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

### Icons

- Match stroke weight to the adjacent text: `1.5px` beside regular (400) text, `2px` beside medium or semibold (500 to 600), `2.5px` beside bold. One stroke convention per surface; never mix icon libraries with different stroke conventions on one toolbar.
- Size inline icons relative to the text, typically `1em` to `1.25em`, so the pair scales together.
- One SVG, drawn with `currentColor`, with hover, selected, and disabled states driven by CSS color and opacity. Strip hardcoded fills on import. Never ship separate assets per state.
- Where a set offers outline and filled variants, outline is the default and fill marks the active state. Never use them interchangeably.
- Under `dir="rtl"`, flip icons whose meaning is tied to reading direction (navigation arrows, chevrons, text-alignment glyphs, send) and leave the rest alone (logos, checkmarks, clocks, media playback).
- Design at render size. A 16px icon drawn on a 24px grid renders soft; use the set's native grid sizes.

### Hit areas

WCAG 2.5.8 (AA) requires a 24x24 CSS-pixel target or one of its exceptions (spacing, equivalent control, inline, user-agent, essential). Under the spacing exception a 20px target passes with a 4px gap. 44x44px is 2.5.5 (AAA) and the usual touch target; 40x40px is a desktop heuristic where density permits. A finding against the heuristics is never a blocker; one against 2.5.8 is. Extend the target with padding or a pseudo-element on a wrapper or the `<button>`, never on an `<input>` (form controls do not render pseudo-elements reliably), rather than enlarging the glyph (`details/accessibility.md` rule accessibility-7). Never let invisible hit areas overlap, and give decorative layers `pointer-events: none` so a glow never swallows the click meant for the control beneath it. Every drag interaction needs a single-pointer alternative, such as buttons or a menu that move the same item (2.5.7).

## Accessibility

Prefer native HTML first. Add ARIA only when native semantics cannot express the interaction. Focus rings, keyboard reachability, link text, label binding, touch targets, and reduced motion are covered in `details/accessibility.md` rules accessibility-1, 3, 7, 11, and 12, and in [motion.md](motion.md).

### Critical checks

- Every interactive control has an accessible name.
- Icon-only buttons use `aria-label` or `aria-labelledby`. Decorative icons use `aria-hidden`.
- Inputs, selects, and textareas are labeled.
- Focus is visible and restored after a modal or dialog closes.
- Prefer native `<dialog>` opened with `showModal()`, which makes the background inert and handles Escape. A custom overlay sets `inert` on the background and `role="dialog"` with `aria-modal="true"` on itself. Either way, move focus inside on open (to the least destructive action in a destructive confirm), return it to the trigger on close, and add `overscroll-behavior: contain` so the background does not scroll.
- Client-side route changes reset nothing. Update `document.title` and move focus to the new view's `<h1>` (given `tabindex="-1"`) or `<main>`.
- Do not use `tabindex` greater than `0`. Composite widgets (tabs, menus, toolbars, radio groups) take one Tab stop with roving tabindex: the active item is `0`, the rest `-1`, and arrow keys move both. Where focus must stay in an input, as in a combobox, point `aria-activedescendant` at the highlighted option instead.
- A focused element is never fully hidden behind sticky chrome (2.4.11); the `scroll-padding-block-start` rule under Layout is the fix.
- Never set `maximum-scale=1` or `user-scalable=no` in the viewport meta. Text survives 200% resize (1.4.4) and the page reflows at 320px without horizontal scrolling (1.4.10).
- Style `:focus-visible`, not bare `:focus`. A custom ring is at least `2px` solid, verified against every adjacent color it crosses and preserved in forced-colors mode. Never `outline: none` without a verified replacement.
- Do not use `div` or `span` as a button when a native `button` works.

### Forms

- Field errors are linked with `aria-describedby`, and invalid fields set `aria-invalid`.
- Required fields are announced, and helper text is associated with the field.
- Keep submit enabled until the request starts. While it runs, mark the button `aria-disabled="true"` and `aria-busy`, show the spinner beside the original label, and ignore repeat clicks in the handler; native `disabled` on the focused button drops focus to `<body>`. Validate on submit, mark failing fields `aria-invalid`, and focus the first invalid field. A submit disabled until the form is valid hides what is wrong.
- Fields about the user carry a valid `autocomplete` token (1.3.5) and a descriptive `name`, inside a real `<form>`, so password managers and one-time-code autofill work. Pick `type` and `inputmode` for the right mobile keyboard: `type="text" inputmode="numeric"` for codes and card numbers, `inputmode="decimal"` for money.
- Announce changes by the first matching rule: focus moves there anyway (nothing extra); tied to a control (`aria-describedby`); non-urgent and untied, such as a toast or result count (`role="status"`, rendered empty before its text changes); urgent and untied (`role="alert"`, errors only).
- Never move focus to a toast, and never put the only path to an action inside one that auto-dismisses.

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
- Anything moving, blinking, or updating on its own for more than five seconds needs a visible pause control when it carries information (2.2.2): carousels, tickers, video with speech. A muted decorative loop is exempt and follows the Interaction rule above. Toasts carrying an action or an error stay until dismissed.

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

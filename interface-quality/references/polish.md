# Polish Rules

Polish is the collection of small details that makes an interface feel intentional. Apply these rules when the user says the UI "feels off", asks for polish, or when you are doing a final quality pass.

## Concentric Border Radius

When nesting rounded elements, the outer radius should equal the inner radius plus the padding between them:

```text
outerRadius = innerRadius + padding
```

Use this when nested surfaces sit close together. If padding is larger than about 24px, treat the layers as separate surfaces and choose each radius independently.

```tsx
// Good: 16px outer radius, 8px padding, 8px inner radius.
<div className="rounded-2xl p-2">
  <div className="rounded-lg">...</div>
</div>

// Bad: same radius on both layers.
<div className="rounded-xl p-2">
  <div className="rounded-xl">...</div>
</div>
```

Mismatched nested radii are one of the fastest ways to make a UI feel machine-made.

## Optical Alignment

Align visually, not only mathematically.

- Text plus icon buttons often need slightly less padding on the icon side.
- A good starting point: `icon-side padding = text-side padding - 2px`.
- Play icons usually need a small right shift because triangles are visually left-heavy.
- Asymmetric icons such as stars, arrows, and carets may need SVG/viewBox adjustment rather than component-level margins.
- Toolbar icons should share size, stroke width, and optical center.

```tsx
<button className="flex items-center gap-2 pl-4 pr-3.5">
  <span>Continue</span>
  <ArrowRightIcon />
</button>
```

## Shadows, Borders, And Depth

For cards, buttons, menus, and elevated containers, prefer subtle layered shadows or shadow-rings over hard borders when the border is acting as depth.

Keep real borders for dividers, table cells, form inputs, and dense separators where the border is structural.

Useful light-mode shadow-ring:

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

For dark mode, a single soft white ring often works better than layered dark shadows:

```css
--shadow-border: 0 0 0 1px rgba(255, 255, 255, 0.08);
--shadow-border-hover: 0 0 0 1px rgba(255, 255, 255, 0.13);
```

Rules:

- Shadows should share one light direction.
- Avoid pure black shadows; use translucent neutral colors.
- Animate shadow changes with `transition-property: box-shadow` or via pseudo-element opacity.
- Do not replace structural dividers with shadows.

## Image Outlines

Images often need a subtle inset outline so they sit cleanly on varied backgrounds.

Use neutral black/white, not palette-tinted colors:

```tsx
<img
  className="outline outline-1 -outline-offset-1 outline-black/10 dark:outline-white/10"
  src={src}
  alt={alt}
/>
```

Rules:

- Light mode: `rgba(0, 0, 0, 0.1)`.
- Dark mode: `rgba(255, 255, 255, 0.1)`.
- Use `outline`, not `border`, so layout size does not change.
- Do not use accent-colored or tinted neutral outlines for images.

## Typography Details

Use `text-wrap: balance` for headings and short titles where even line distribution matters. It is meant for short blocks, not long prose.

Use `text-wrap: pretty` for short-to-medium paragraphs, descriptions, captions, list items, and card text. Skip it for very long text and code/preformatted content.

```tsx
<h1 className="text-balance">...</h1>
<p className="text-pretty">...</p>
```

Apply font smoothing once at the root when it fits the project:

```tsx
<html className="antialiased">
```

Use tabular numbers for any number that changes, aligns in a column, or participates in data comparison:

```tsx
<span className="tabular-nums">{count}</span>
```

Use tabular numbers for counters, timers, prices that update, table numeric columns, scoreboards, dashboards, and animated numbers. Do not automatically use them for phone numbers, zip codes, decorative large numerals, or version numbers.

## Hit Areas

Interactive elements need at least a 40x40px hit area, ideally 44x44px for touch-heavy UI.

If the visible target is smaller, extend the hit area with padding or a pseudo-element:

```css
.small-control {
  position: relative;
  width: 20px;
  height: 20px;
}

.small-control::after {
  content: "";
  position: absolute;
  top: 50%;
  left: 50%;
  width: 40px;
  height: 40px;
  transform: translate(-50%, -50%);
}
```

Never let invisible hit areas overlap.

## Interaction Polish

- Buttons should have clear hover, focus, active, disabled, and loading states.
- Active press feedback should be subtle and reversible.
- Use `scale(0.96)` as a strong default for button press feedback; avoid values below `0.95`.
- Loading states should preserve layout to avoid jumps.
- Success states should close the loop clearly.
- Empty states should explain what is empty and offer one clear next action.
- Icon swaps should animate with opacity, scale, and optionally a small blur rather than visibility toggles.

## Common Before/After Fixes

| Before | After |
| --- | --- |
| Parent and child both use `rounded-xl` | Calculate concentric radii, e.g. outer `rounded-2xl` with inner `rounded-lg` and `p-2` |
| Equal padding on text+icon button | Reduce icon-side padding by about 2px |
| Solid border used for card depth | Use a subtle shadow-ring and keep borders for structural separators |
| Image edge blends into the surface | Add inset `outline-black/10 dark:outline-white/10` |
| Counter uses proportional numbers | Add tabular number styling |
| Small icon is the only hit target | Add padding or a non-overlapping pseudo-element hit area |
| Icon-only button has no label | Add `aria-label` and hide decorative SVG |
| Press state scales to `0.9` | Use subtle `scale(0.96)` |

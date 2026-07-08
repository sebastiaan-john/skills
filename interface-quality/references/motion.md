# Motion Rules

Motion should clarify state, preserve spatial continuity, or provide feedback. It should not slow down frequent work.

## Decision Flow

1. Is this high-frequency, keyboard-driven, or speed-critical? Use no animation or a very small state change.
2. Is an element entering or leaving? Use a fast ease-out/ease-in pair.
3. Is an on-screen element moving or morphing? Use ease-in-out or a spring.
4. Is it gesture-driven or interruptible? Prefer a spring.
5. Is it decorative? Remove it unless the context is playful/creative and the motion adds value.

## Timing

- Press and hover feedback: 100-180ms.
- Small state changes: 150-220ms.
- Tooltips and dropdowns: 150-250ms.
- Modals and drawers: 200-300ms.
- Page transitions: 250-400ms only when they preserve context.
- User-initiated UI animation should usually stay under 300ms.
- Similar elements moving together use the same duration and easing.
- Stagger delays should be subtle; prefer 30-50ms per item.

## Easing

- Entrances: `ease-out`.
- Exits: `ease-in`, usually shorter and subtler than enter.
- Movement already on screen: `ease-in-out`.
- Constant progress/time indicators: `linear`.
- Avoid `ease-in` for user feedback because it feels sluggish.

Good general CSS curve:

```css
transition-timing-function: cubic-bezier(0.2, 0, 0, 1);
```

## Implementation

- Default to animating `transform` and `opacity`.
- Avoid animating `width`, `height`, `top`, `left`, `margin`, `padding`, or large filters.
- Use CSS transitions for simple interruptible state changes.
- Use springs for gesture-driven or interruptible motion.
- Use keyframes for one-shot staged sequences.
- Do not use `transition: all`; list exact properties.
- Use `will-change` only for active `transform`, `opacity`, or small `filter` animation.

## Interruptibility

Users change intent mid-interaction. Interactive animations should retarget smoothly when state changes.

| | CSS transitions | CSS keyframes |
| --- | --- | --- |
| Behavior | Interpolate toward the latest state | Run on a fixed timeline |
| Interruptible | Yes | Usually no |
| Best for | Hover, toggle, open/close, active states | One-shot staged sequences |

```css
/* Good: interactive drawer can reverse mid-animation. */
.drawer {
  transform: translateX(-100%);
  transition: transform 200ms ease-out;
}

.drawer[data-open="true"] {
  transform: translateX(0);
}

/* Avoid: keyframes for an interactive open/close surface. */
.drawer[data-open="true"] {
  animation: slide-in 200ms ease-out forwards;
}
```

## Enter, Exit, And Stagger

Do not animate one giant wrapper when the content has meaningful parts. Split into semantic chunks: title, description, controls, supporting content.

Good enter recipe:

- opacity `0` to `1`
- `translateY(8px-12px)` to `0`
- optional `blur(4px)` to `0`
- 200-400ms depending on context
- small stagger, usually 50-100ms between chunks

Exit should be softer than enter:

- shorter duration, usually 120-180ms
- smaller translate, e.g. `-8px` or `-12px`
- lower drama; the user is moving on

Avoid full-height exits unless spatial context matters, such as closing a drawer or returning a card to a list.

## Component Patterns

- Buttons can use `scale(0.96)` on press; avoid values below `0.95`.
- Popovers, dropdowns, and tooltips should use an appropriate `transform-origin`.
- Avoid animating from `scale(0)`; start near `scale(0.95)`.
- Animate icon swaps with opacity/scale/blur instead of toggling visibility.
- Conditional render exit animations need an exit wrapper/presence pattern in frameworks that require one.
- Disable interactions on exiting elements.

Contextual icon animation defaults:

- Enter: opacity `0` to `1`, scale `0.25` to `1`, blur `4px` to `0`.
- Exit: opacity `1` to `0`, scale `1` to `0.25`, blur `0` to `4px`.
- With Motion/Framer Motion, use a spring with `duration: 0.3` and `bounce: 0` for professional UI.
- Without a motion library, keep both icons in the DOM and cross-fade with CSS so enter and exit both animate.

## Transition Specificity

Never use `transition: all` or Tailwind's broad `transition` utility when a narrower transition is possible.

```css
/* Good */
.button {
  transition-property: transform, background-color;
  transition-duration: 150ms;
  transition-timing-function: ease-out;
}

/* Bad */
.button {
  transition: all 150ms ease-out;
}
```

In Tailwind, prefer utilities like `transition-transform` or bracketed property lists such as `transition-[opacity,transform,filter]`.

## Will-Change

`will-change` can fix first-frame stutter by pre-promoting a layer, especially in Safari, but it costs memory.

Use it only when needed:

```css
.animated-card {
  will-change: transform, opacity;
}
```

Avoid:

- `will-change: all`
- non-compositor properties such as `background-color`, `padding`, `width`, or `height`
- adding `will-change` to every animated element preemptively

## Reduced Motion

- Preserve meaning without motion.
- Replace large movement with opacity or instant state changes.
- Disable non-essential looping animation.

```css
@media (prefers-reduced-motion: reduce) {
  *, ::before, ::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    scroll-behavior: auto !important;
    transition-duration: 0.01ms !important;
  }
}
```

## Context Weighting

- Productivity tools: prioritize restraint, speed, and frequency reduction.
- SaaS dashboards: prioritize clarity, continuity, and fast feedback.
- Marketing pages: allow more expressive motion, but keep forms and navigation fast.
- Creative/portfolio work: delight is allowed, but performance and accessibility still apply.
- Kids/playful apps: stronger personality is acceptable; keep controls predictable.

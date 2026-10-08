# Motion

The single source of truth for motion values in this skill. Copy the numbers from here. Never approximate one.

## 1. Should it animate at all?

Ask how often a user will see the animation.

| Frequency | Decision |
| --- | --- |
| 100+ times/day (keyboard shortcuts, command palette toggle) | No animation. Ever. |
| Tens of times/day (hover effects, list navigation) | Remove or drastically reduce |
| Occasional (modals, drawers, toasts) | Standard animation |
| Rare / first-time (onboarding, feedback, celebrations) | Can add delight |

Never animate keyboard-initiated actions. They repeat hundreds of times daily, and animation makes them feel slow, delayed, and disconnected from the user's input. Raycast has no open/close animation, which is correct for something used hundreds of times a day.

Every animation must answer "why does this animate?" with one of these purposes, named explicitly:

- **Feedback.** Confirming the interface heard the user (press scale, hold-to-confirm fill).
- **Spatial consistency.** Showing where something came from or went. A toast enters and exits from the same edge, which makes swipe-to-dismiss feel intuitive.
- **State indication.** Making a state change legible (a morphing button, an expanding accordion).
- **Preventing a jarring change.** Content that teleports, appears, or vanishes with no bridge feels broken.
- **Explanation.** Motion that demonstrates how a feature works (marketing and onboarding only).
- **Delight.** Allowed only at the rare / first-time tier.

"It looks cool" is not a purpose. If you cannot name one of the words above, delete the animation.

Decoration hurts on functional, information-dense UI. A decorative mouse-tracking effect is fine on a marketing page. On a functional graph in a banking app, no animation is better. Data the user is trying to read or act on should not move for style.

## 2. Easing

Decision order:

- Entering or exiting: **`ease-out`** (starts fast, feels responsive).
- Moving or morphing on screen: **`ease-in-out`**.
- Hover or color change: **`ease`**.
- Constant motion (marquee, progress, time indicators): **`linear`**.
- Default: **`ease-out`**.

Never use `ease-in` on UI. It starts slow, delaying the exact moment the user is watching most closely. `ease-out` at 200ms feels faster than `ease-in` at 200ms. Exits should be shorter and subtler than entrances, not slower-starting.

Built-in CSS easings are too weak for deliberate motion. Use strong custom curves, declared as tokens that match the repo's naming:

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);        /* strong ease-out for UI */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);    /* strong ease-in-out for on-screen movement */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);     /* iOS-like drawer curve (Ionic) */
```

Two more curves worth knowing: `cubic-bezier(0.2, 0, 0, 1)` as a general-purpose UI curve, and `cubic-bezier(0.16, 1, 0.3, 1)` for scroll-reveal entrances. Find curves at [easing.dev](https://easing.dev/) or [easings.co](https://easings.co/) rather than hand-rolling them.

On reversible transitions, mirror the easing so the outbound path matches the return path. Use inverse cubic-bezier control points for the two directions.

## 3. Duration

| Element | Duration |
| --- | --- |
| Button press and hover feedback | 100-180ms (press feedback 100-160ms) |
| Tooltips, small popovers | 125-200ms |
| Small state changes | 150-220ms |
| Dropdowns, selects | 150-250ms |
| Modals, drawers | 200-500ms (keep modals near 200-300ms; drawers earn the top of the range) |
| Page transitions | 250-400ms, and only when they preserve context |
| Marketing / explanatory | Can be longer |

UI animations stay under 300ms. A 180ms dropdown feels more responsive than a 400ms one. Similar elements moving together share one duration and one curve.

Speed is also perception. A faster-spinning spinner makes loading feel faster at identical load times. Tooltips that open instantly after the first one in a toolbar (skip delay, skip animation) make the whole toolbar feel faster.

## 4. Springs

Springs simulate physics, so they feel natural and they have no fixed duration. They settle based on their parameters. Reach for them for drag with momentum, elements that should feel alive (Apple's Dynamic Island), gestures a user may reverse mid-motion, and decorative mouse-tracking.

Think in Apple's two parameters rather than the mass/stiffness/damping triplet:

- **Damping ratio** controls overshoot. `1.0` is critically damped: no bounce, smooth settle. Below `1.0` overshoots and oscillates. Lower is bouncier.
- **Response** is how quickly the value reaches the target, in seconds. Lower is snappier. This is not a duration. A spring's settle time emerges from its parameters.

Defaults: start most UI at damping `1.0`. Add bounce (damping about `0.8`) only when the gesture itself carried momentum, such as a flick, a throw, or a drag release. Overshoot on a menu that just faded in feels wrong. Overshoot on a card you flicked feels right.

Concrete values Apple ships:

| Interaction | Damping | Response |
| --- | --- | --- |
| Move / reposition (for example PiP) | `1.0` | `0.4` |
| Rotation | `0.8` | `0.4` |
| Drawer / sheet | `0.8` | `0.3` |

Motion (formerly Framer Motion) exposes the same model as `bounce` + `duration`, where `bounce` is roughly `1 - damping` and `duration` is the response:

```js
import { animate } from 'motion';

// Critically damped default, no overshoot
animate(el, { y: 0 }, { type: 'spring', bounce: 0, duration: 0.4 });

// Momentum interaction, a little bounce, only because a flick preceded it
animate(el, { y: target }, { type: 'spring', bounce: 0.2, duration: 0.4 });
```

A general-purpose UI spring is `{ type: "spring", duration: 0.5, bounce: 0.2 }`. Keep bounce subtle (0.1-0.3) and reserve visible bounce for drag-to-dismiss and playful moments. Icon swaps in professional UI use `{ type: "spring", duration: 0.3, bounce: 0 }`. If a library only exposes the physics triplet, `{ mass: 1, stiffness: 100, damping: 10 }` is the traditional starting point, and `{ stiffness: 100, damping: 20 }` is a calmer variant for ambient micro-interactions.

Decompose 2D motion into independent X and Y springs. A single spring driving a 2D distance desyncs when X and Y have different velocities.

Mouse-tracking interactions should interpolate through a spring rather than binding the value straight to pointer position, which feels artificial because it has no momentum:

```jsx
import { useSpring } from 'framer-motion';

const springRotation = useSpring(mouseX * 0.1, { stiffness: 100, damping: 10 });
```

Do this only when the motion is decorative.

## 5. Interruptibility

Every animation should be interruptible and redirectable at any moment. A user must be able to grab a moving element mid-flight and reverse it without waiting. A closing modal that the user grabs again should follow the finger, not finish closing and then reopen.

- Never lock out input during a transition.
- Always animate from the presentation value, the element's live on-screen transform, never from the logical target value. Starting from the target causes a visible jump.
- CSS **transitions** retarget from the current state mid-animation. **Keyframes** restart from zero. Anything triggered rapidly or reversible mid-motion (toasts stacking, toggles, drags, expand and collapse) must use transitions or springs.
- Springs carry velocity through an interrupt, which is why they suit gestures. When a gesture reverses, blend velocity instead of hard-cutting it. Replacing one animation with another at a reversal creates a velocity discontinuity that reads as a brick wall. Pick a spring library that re-targets from the current velocity.
- Keyframes are still right for one-shot staged sequences that nothing interrupts.

| | CSS transitions | CSS keyframes |
| --- | --- | --- |
| Behavior | Interpolate toward the latest state | Run on a fixed timeline |
| Interruptible | Yes | Usually no |
| Best for | Hover, toggle, open/close, active states | One-shot staged sequences |

Animate entry without JavaScript using `@starting-style`:

```css
.toast {
  opacity: 1;
  transform: translateY(0);
  transition: opacity 400ms ease, transform 400ms ease;

  @starting-style {
    opacity: 0;
    transform: translateY(100%);
  }
}
```

Legacy fallback: `useEffect(() => setMounted(true), [])` with a `data-mounted` attribute. In frameworks where a conditional render unmounts immediately, exit animations need a presence or exit-wrapper pattern, and exiting elements should stop accepting interaction.

## 6. Origin and physicality

- **Never animate from `scale(0)`.** Nothing in the real world appears from nothing. Start from `scale(0.9)` to `scale(0.97)` combined with `opacity: 0`. Even a barely visible initial scale makes the entrance feel real, like a balloon that still has a shape when deflated.
- **Popovers, dropdowns, and tooltips scale from their trigger**, not from center: `transform-origin: var(--transform-origin)` in Base UI. Modals are exempt. They are not anchored to a trigger, they appear centered in the viewport, and `transform-origin: center` is correct there.
- **Press feedback.** `transform: scale(0.97)` on `:active` with `transition: transform 160ms ease-out`. Keep it subtle: 0.95 to 0.98, with 0.96 as a strong default and nothing below 0.95. This applies to any pressable element. `-translate-y-[1px]` is an alternative that reads as a physical push.
- **Tooltips skip the delay on subsequent hovers.** Delay the first tooltip to prevent accidental activation, then open adjacent tooltips instantly with no animation (`transition-duration: 0ms` on a `data-instant` state).
- **Translate in percentages.** Percentage values in `translate()` are relative to the element's own size, so `translateY(100%)` moves an element by its own height whatever its dimensions. This is how Sonner positions toasts and how Vaul hides a drawer before animating it in. Prefer percentages over hardcoded pixels.
- **`scale()` scales children too**, including font size, icons, and content. That is a feature for press feedback.
- **3D depth** comes from `rotateX()` / `rotateY()` with `transform-style: preserve-3d`. Orbits, coin flips, and depth effects need no JavaScript.
- **`clip-path: inset(top right bottom left)`** is a first-class animation tool. Each value eats into the element from that side. Use it for reveal-on-scroll (`inset(0 0 100% 0)` to `inset(0 0 0 0)`), hold-to-delete overlays, seamless tab color transitions (duplicate the tab list, style the copy as active, clip the copy to the active tab), and comparison sliders (overlay two images, clip the top one, drive the right inset from drag position).

A good default entrance: opacity `0` to `1`, `translateY(8px-12px)` to `0`, optionally `blur(4px)` to `0`, over 200-400ms depending on context. Contextual icon swaps enter with opacity `0` to `1`, scale `0.25` to `1`, blur `4px` to `0`, and exit by reversing it. Split a large entrance into semantic chunks (title, description, controls, supporting content) rather than animating one giant wrapper. Exits are softer: 120-180ms, a smaller translate such as `-8px` or `-12px`, less drama, because the user is already moving on. Avoid full-height exits unless spatial context matters, such as closing a drawer or returning a card to a list.

When a crossfade shows two overlapping states despite tuning easing and duration, add subtle `filter: blur(2px)` during the transition. Blur bridges the visual gap so the eye perceives one transformation instead of two objects swapping. The same move smooths an icon morph and the blur-up when a real image replaces its placeholder. Keep transition-time blur under 20px, because heavy blur is expensive, especially in Safari.

## 7. Asymmetric timing

Slow where the user is deciding, fast where the system is responding. Symmetric timing on a press-and-release or hold interaction is a finding.

```css
.overlay { transition: clip-path 200ms ease-out; }            /* release: fast */
.button:active .overlay { transition: clip-path 2s linear; }  /* press: slow, deliberate */
```

## 8. Stagger

When several elements enter together, offset each by a small delay so they resolve in reading order. Simultaneous motion splits attention. A stagger hands the eye a path.

Use 30-80ms between items, staying near 30-50ms for dense lists, and 50-100ms between larger semantic chunks. Longer delays make the interface feel slow. Stagger is decorative, so it must never block interaction while it plays.

```css
.item { opacity: 0; transform: translateY(8px); animation: fadeIn 300ms ease-out forwards; }
.item:nth-child(2) { animation-delay: 50ms; }
.item:nth-child(3) { animation-delay: 100ms; }
@keyframes fadeIn { to { opacity: 1; transform: translateY(0); } }
```

## 9. Performance

- **Animate `transform` and `opacity` only.** They skip layout and paint and run on the GPU. `width`, `height`, `margin`, `padding`, `top`, and `left` trigger all three rendering steps.
- **Never `transition: all`.** It animates unintended properties off the GPU. List exact properties, or use a bracketed property list such as `transition-[opacity,transform,filter]` in Tailwind. In Tailwind 4, `transition-transform` covers `transform, translate, scale, rotate` and `hover:` already compiles under `@media (hover: hover)`; in Tailwind 3 it covers `transform` only and `hover:` is ungated.
- **Put an entrance's hidden state in the `from` keyframe with `animation-fill-mode: both`**, never `opacity: 0` in the base rule. An item whose animation never runs (reduced motion, a failed script) has to stay visible.
- **Do not drive child transforms from a CSS variable on the parent.** Changing an inherited variable recalculates styles for every child. Set `transform` directly on the element instead.

  ```js
  element.style.setProperty('--swipe-amount', `${d}px`); // bad: recalc on all children
  element.style.transform = `translateY(${d}px)`;        // good: only this element
  ```

- **Framer Motion / Motion shorthands are not hardware accelerated.** `x`, `y`, and `scale` run on the main thread through `requestAnimationFrame` and drop frames while the page is busy. Use the full transform string when motion runs during loads.

  ```jsx
  <motion.div animate={{ x: 100 }} />                          // drops frames under load
  <motion.div animate={{ transform: "translateX(100px)" }} />  // hardware accelerated
  ```

- **CSS animations beat JavaScript under load**, because they run off the main thread. Use CSS for predetermined motion and JavaScript or springs for dynamic, interruptible, gesture-driven motion.
- **WAAPI gives JavaScript control with CSS performance**: hardware accelerated, interruptible, no library.

  ```js
  element.animate([{ clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0 0)' }], {
    duration: 1000,
    fill: 'forwards',
    easing: 'cubic-bezier(0.77, 0, 0.175, 1)',
  });
  ```

- **Never drive animation from `window.addEventListener("scroll")`** or from scroll position held in component state. Both run work on every scroll frame. Use `useScroll()`, `IntersectionObserver`, GSAP ScrollTrigger, or CSS scroll-driven animations (`animation-timeline: view()`).
- **Use `will-change` only for an active `transform`, `opacity`, or small `filter` animation**, where it fixes first-frame stutter by pre-promoting a layer, especially in Safari. It costs memory. Name the property you animate (`scale` for `scale`, `transform` for `transform`). Never `will-change: all`, never on non-compositor properties, never preemptively on every animated element. Any of these values makes the element the containing block for its `position: fixed` descendants, so a fixed modal or tooltip inside it stops tracking the viewport, and creates a stacking context that can reorder `z-index` against siblings.
- **Suppress transitions on a theme switch.** Flipping the theme changes color, background, border, and shadow on nearly every element at once, and every transition on those properties fires together, so the switch smears. Inject `*,*::before,*::after{transition:none !important}`, force a reflow so the new colors commit, then remove the style on the next frame.
- **Skip enter animations on the first render.** `initial={false}` on `AnimatePresence` keeps list and presence entrances off page load; check it leaves an intentional page entrance intact.
- **Keep per-frame positional change below the perception threshold** to avoid strobing. For very fast motion, a subtle motion blur or stretch encodes speed better than a hard sharp streak.

## 10. Reduced motion and input-aware motion

Reduced motion means fewer and gentler animations, not zero. Keep opacity and color transitions that aid comprehension. Remove movement and position changes. Honor three independent signals:

- **`prefers-reduced-motion: reduce`.** Replace slides, springs, and parallax with short opacity cross-fades or static transitions. Drop elastic and overshoot. Collapse infinite loops, scroll hijacks, and magnetic physics to static.
- **`prefers-reduced-transparency: reduce`.** Make translucent surfaces frostier or solid. Raise background opacity and drop the blur.
- **`prefers-contrast: more`.** Near-solid backgrounds with a defined, contrasting border.

```css
@media (prefers-reduced-motion: reduce) {
  .sheet { transition: opacity 200ms ease; transform: none !important; }
}
@media (prefers-reduced-transparency: reduce) {
  .toolbar { background: white; backdrop-filter: none; }
}
```

```jsx
const reduce = useReducedMotion();
const closedX = reduce ? 0 : '-100%';
```

Also avoid full-viewport moving backgrounds, slow looping oscillations near 0.2 Hz (one cycle per five seconds), and abrupt brightness jumps. Ease dark and light theme changes. Make large moving objects semi-transparent while they travel, and fade big surfaces out during a large reposition, back in once settled.

Gate hover motion behind input capability, because touch devices fire hover on tap and produce false positives:

```css
@media (hover: hover) and (pointer: fine) {
  .element:hover { transform: scale(1.05); }
}
```

Where a control draws its own pressed state, set `-webkit-tap-highlight-color: transparent` so the default gray flash on touch does not double it.

## 11. Cohesion

Match motion to the component's personality and to the rest of the product. A playful component can be bouncier. A professional dashboard stays crisp and fast. Sonner feels right partly because its easing, duration, visual design, and even its name are in harmony: slightly slower than typical UI motion, and `ease` rather than `ease-out`, to read as elegant.

Curves and durations belong in shared tokens. Five hand-typed cubic-beziers that almost match are a consolidation problem. The opacity and height combination for items entering and leaving a list has no formula. Adjust until it feels right.

## 12. Debugging

- **Slow motion.** Bump the duration 2x to 5x, or set playback to 10% in the DevTools Animations panel. Check that colors crossfade cleanly instead of showing two distinct states, that easing does not start or stop abruptly, that `transform-origin` is right, and that coordinated properties stay in sync.
- **Frame by frame.** The Chrome DevTools Animations panel reveals timing drift between coordinated properties that is invisible at full speed.
- **Real devices for gestures.** Connect a phone, open the dev server by IP, and use Safari remote devtools. A simulator is an acceptable fallback, real hardware is better.
- **Fresh eyes the next day.** Imperfections invisible during development surface later.

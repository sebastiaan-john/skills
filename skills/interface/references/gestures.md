# Gestures, materials, and foundations

Apple's approach to fluid interfaces, translated to the web, plus the drag details that make a gesture feel physical. Motion values, springs, interruptibility, and reduced motion live in [motion.md](motion.md).

The through-line: an interface feels alive when motion starts from the current on-screen value, inherits the user's velocity, projects momentum forward, and can be grabbed and reversed at any instant.

Apple frames design as serving four human needs: safety and predictability, understanding, achievement, and joy.

## 1. Response: kill latency

The moment lag appears, the feeling of directness falls off a cliff. Response is the foundation everything else is built on.

- **Respond on pointer-down, not on release.** Highlight a button the instant it is pressed. Waiting for `click` or touch-up to show feedback feels dead.
- **Be vigilant about every latency.** Audit debounces, artificial timers, transition waits, and the 300ms tap delay. Anything on the input path that is not essential is a regression.
- **Feedback must be continuous during the interaction, not just at the end.** For a drag, slider, or drawer, update the UI 1:1 with the pointer the whole way through. Never animate only when the gesture completes.

```css
/* Feedback lives on the press, and it is instant */
.button:active {
  transform: scale(0.97);
  transition: transform 100ms ease-out;
}
```

## 2. Direct manipulation: 1:1 tracking

Touch and content should move together. When the user drags something it must stay glued to the finger, and it must respect the offset from where they grabbed it. Snapping to the element's center on grab breaks the illusion immediately.

- Use Pointer Events with `setPointerCapture` so tracking continues even when the pointer leaves the element's bounds.
- Track a short velocity and position history (the last few `pointermove` events), not just the current point. You need velocity at release.

```js
el.addEventListener('pointerdown', (e) => {
  el.setPointerCapture(e.pointerId);
  const grabOffset = e.clientY - el.getBoundingClientRect().top; // respect where they grabbed
  // track position + timestamp history for velocity
});
```

## 3. Velocity handoff: the seam between drag and animation

When a gesture ends, the animation must continue at the finger's exact velocity, so there is no visible seam between dragging and animating. This is the detail that most separates fluid from fine.

Pass the pointer's release velocity as the spring's initial velocity. Some spring APIs want relative velocity, normalized by the remaining distance to the target:

```
relativeVelocity = gestureVelocity / (targetValue - currentValue)
```

An element at `y=50` with a target of `y=150` (100px to go) and a finger moving 50px/s gives an initial spring velocity of `50 / 100 = 0.5`. Motion and Framer Motion take absolute px/s directly through the `velocity` option, so you usually hand them the raw value.

## 4. Momentum projection: animate to where the gesture is going

Take a small input and make a big output. Do not snap to the nearest boundary from the release point. Use velocity to project the resting position, exactly like scroll deceleration, then snap to the target nearest that projected point. This is what makes a flick feel like it throws the element.

Apple's projection function, from the Designing Fluid Interfaces sample code:

```js
// decelerationRate is about 0.998 for normal scroll feel, 0.99 for snappier
function project(initialVelocity /* px/s */, decelerationRate = 0.998) {
  return (initialVelocity / 1000) * decelerationRate / (1 - decelerationRate);
}

const projectedEndpoint = currentPosition + project(releaseVelocity);
const target = nearestSnapPoint(projectedEndpoint);
animateSpringTo(target, { velocity: releaseVelocity });
```

The physics-textbook `v²/(2·decel)` is not what Apple ships. Use the exponential-decay form above. It is the standard behavior in good bottom sheets and carousels such as Vaul and Embla.

Decide reverse versus commit from the velocity **sign** at release, not from position.

## 5. Momentum dismissal and boundary feel

- **Momentum dismissal.** Do not require crossing a distance threshold. Compute velocity as `Math.abs(dragDistance) / elapsedTime` and dismiss when it exceeds about `0.11`, regardless of distance. A quick flick should be enough.

  ```js
  const timeTaken = new Date().getTime() - dragStartTime.current.getTime();
  const velocity = Math.abs(swipeAmount) / timeTaken;

  if (Math.abs(swipeAmount) >= SWIPE_THRESHOLD || velocity > 0.11) {
    dismiss();
  }
  ```

- **Rubber-banding.** At an edge, resist progressively instead of stopping hard. A hard stop reads as frozen. Continuous resistance reads as responsive, but there is nothing more here. The further past the boundary the user drags, the less the element moves.

  ```js
  function rubberband(overshoot, dimension, constant = 0.55) {
    return (overshoot * dimension * constant) / (dimension + constant * Math.abs(overshoot));
  }
  ```

- **Friction instead of hard stops.** Rather than preventing an over-drag entirely, allow it with rising resistance. Things in real life slow down before they stop.
- **Pointer capture.** Once dragging starts, capture pointer events on the element so the drag continues when the pointer leaves its bounds.
- **Multi-touch protection.** Ignore additional touch points after the initial drag begins. Without this, switching fingers mid-drag makes the element jump to the new position.

  ```js
  function onPress() {
    if (isDragging) return;
    // Start drag...
  }
  ```

## 6. Spatial consistency: symmetric paths, anchored origins

If something disappears one way, we expect it to emerge from where it came.

- **Enter and exit along the same path.** A panel that slides in from the right must dismiss to the right. In from the right and out the bottom feels disconnected.
- **Anchor interactions to their source.** A menu, popover, or sheet should originate from the element that triggered it, so the spatial relationship between button and content is obvious. See the origin rules in [motion.md](motion.md).

## 7. Hint in the direction of the gesture

Humans predict a final state from a trajectory. Intermediate motion should telegraph where things are going. Control Center modules grow up and out toward your finger. Make the in-between frames point at the outcome instead of interpolating blindly toward it.

## 8. Gesture design details: the feel checklist

- **Tap.** Highlight on touch-down (instant), commit on touch-up. Add about 10px of hysteresis and hit padding around the target, and allow cancel by dragging away and back.
- **Drag and swipe.** Require a small movement threshold (about 10px of hysteresis) before committing to a direction, then track 1:1.
- **Detect all plausible gestures in parallel from the first move**, then confidently cancel the losers once intent is clear. Avoid recognizers that only report a final state (`swipeleft`-type events). They throw away the continuous tracking you need for feedback.
- **Minimize disambiguation delays.** Double-tap detection unavoidably delays single taps. Only pay that cost where double-tap truly exists.

## 9. Frame-level smoothness

Smoothness is about what is in the frames, not just the frame rate. `requestAnimationFrame` is the web's display-synced clock, the equivalent of `CADisplayLink`. Animate only compositor-friendly properties and hint with `will-change` where motion is imminent. Per-frame thresholds and motion blur are covered in [motion.md](motion.md).

## 10. Materials and depth: translucency conveys hierarchy

Apple uses translucent materials as a floating functional layer that brings structure without stealing focus. On the web, approximate with `backdrop-filter`.

- **Build nav, toolbars, and sheets as translucent layers** (`backdrop-filter: blur()` plus a semi-transparent background) with content scrolling underneath, not opaque bars that consume a fixed strip.
- **Material weight encodes hierarchy.** Darker and heavier materials separate structural regions such as sidebars. Lighter materials draw attention to interactive elements such as buttons. Never stack a light translucent surface on another, because legibility collapses.
- **Bigger surfaces read as thicker**: stronger blur and a deeper shadow than small chips. Consider context-aware shadow, heavier over busy or text content for separation, lighter over plain backgrounds.
- **Dim to focus, separate to keep flow.** A modal task pairs the surface with a dimming scrim and pushes the background back and down. A parallel, non-blocking panel uses translucency and offset without a scrim, so the flow is not broken. For stacked sheets, progressively dim and push back each parent layer.
- **Vibrancy keeps text legible over changing backgrounds.** Over blurred or translucent surfaces, do not use flat gray text. Use higher contrast, slightly heavier weight, and a small letter-spacing bump. Put color on a solid layer, not on the translucent foreground.
- **Scroll edge effects, not hard dividers.** Instead of a 1px border under a sticky header, fade a small blur or gradient mask where content meets floating chrome, and only where floating UI actually overlaps content.
- **Materialize, do not just fade.** For glass and blur surfaces, animate blur radius and scale together on enter and exit, so the surface reads as a real material arriving rather than a plain opacity fade.

```css
.toolbar {
  background: rgba(255, 255, 255, 0.6);
  backdrop-filter: blur(20px) saturate(180%);
  border-top: 1px solid rgba(255, 255, 255, 0.4); /* bright top edge = light catching the material */
}
```

Translucent surfaces must respond to `prefers-reduced-transparency`. See [motion.md](motion.md).

## 11. Multimodal feedback: motion, sound, haptics

1. **Causality.** It must be obvious what caused the feedback. Trigger it on the actual causal event (the toggle flipping, the item snapping home) and match its character to the action's physicality.
2. **Harmony.** The visual, the sound, and the haptic must fire on the same frame. Latency between them destroys the illusion. Do not let a CSS transition lag the audio or the Vibration API.
3. **Utility.** Add feedback only where it earns its place. Reserve haptics and sound for meaningful moments: success, error, commit, snap. Over-feedback trains users to ignore all of it.

## 12. Design foundations: the eight principles

Use these as the names you reason with.

1. **Purpose.** Make with intention and decide what not to build. Every feature asks for the user's time, attention, and trust. Spend that budget only where it pays off.
2. **Agency.** Keep people in control: offer choices, do not force a single path. Back it with forgiveness, easy undo for slips, and a confirmation dialog only for genuinely destructive, irreversible actions. Overusing confirmation trains people to click through.
3. **Responsibility.** Act in the user's interest. Privacy: ask at the right moment, only for what is needed, transparently. Safety: anticipate misuse and harm, especially with AI. An allergy-aware recipe app must not suggest a harmful ingredient. Add previews, confirmations, and disclaimers, and cut a feature whose risk outweighs its value.
4. **Familiarity.** Build on what people already know. Use metaphors that are neither too literal nor too abstract (a trash can means delete) and honor their physics. Be consistent: things that look the same must behave the same and live in the same place, so people can predict what happens next. Only break a familiar pattern if you can prove it is better, then test it rather than assuming.
5. **Flexibility.** Design for different contexts, devices, and the full range of abilities. Adapt to the platform (a phone is quick touch, a desktop is deep workflows with precise pointer control) and to the situation. Design inclusively for age, language, expertise, and accessibility. When no single layout fits everyone, let people personalize: rearrange controls, hide what they do not use.
6. **Simplicity, not minimalism.** Strip the unnecessary so the core purpose shines. Burying everything in one place looks minimal but is not simple. Be concise (plain language, no jargon, fewer steps) and clear (use order, spacing, and contrast so the most important thing is the most obvious). Every element earns its place, and sometimes adding context simplifies, like a video scrubber that shows time remaining. Show the common path first and advanced options one level deeper.
7. **Craft.** Uncompromising attention to detail builds trust: beautiful typography, colors that adapt to light and dark, clear iconography, and responsive animations that give immediate, natural feedback. Nothing is random. Every spacing, timing, and alignment value is a deliberate choice you can defend. Jittery scroll, misaligned icons, and layouts that break on rotation read as carelessness. Craft needs iteration and longevity, so keep evolving the design as features and hardware change.
8. **Delight.** The result of getting the other seven right, not confetti tacked on top. Decide the emotion you want people to feel (calm, confident, excited) and reinforce it in every decision.

Tactical rules that serve these:

- **Feedback comes in four kinds:** status, completion, warning, error. Confirm meaningful actions, expose ongoing status, warn before problems, and validate inline rather than on submit.
- **Wayfinding.** Every screen should answer: where am I, where can I go, what is there, how do I get out. Never trap the user.
- **Grouping and mapping.** Proximity implies relationship. Place a control near what it affects and arrange controls to mirror what they change. If you need a label to explain a control, the mapping is weak.
- **Direct, specific labels beat safe generic ones.** Name nav items for their contents ("Progress", "Library") rather than vague umbrellas ("Home"). Specificity creates predictability.

## 13. Process

- **Prototype interactively.** An interactive demo is worth a million static designs. You discover the interface by building and playing with it, and a working prototype sets a concrete bar that prevents a mediocre final implementation.
- **Design interaction and visuals together.** You should not be able to tell where one ends and the other begins. Motion is not a layer added after the pixels.
- **Test with real people in real context**, and review motion with fresh eyes, in slow motion or frame by frame, to catch what is invisible at full speed.

## Quick reference

| Need | Technique | Concrete value |
| --- | --- | --- |
| Gesture to spring velocity | Hand off release velocity | `gestureVelocity / (target - current)` if normalized |
| Flick landing point | Project momentum | `current + (v/1000)·d/(1-d)`, `d` about `0.998` |
| Dismiss on flick | Velocity, not distance | `Math.abs(distance) / elapsedMs > 0.11` |
| Interrupt cleanly | Start from the presentation value | read the live on-screen transform |
| Avoid the reversal brick wall | Carry velocity through the re-target | a spring that blends velocity |
| Decide reverse versus commit | Use the velocity sign, not position | at release |
| 1:1 drag | Pointer Events plus capture | respect the grab offset |
| Feedback | On pointer-down, continuous | never only at the end |
| Boundary | Rubber-band, do not hard-stop | progressive resistance, constant `0.55` |
| Gesture threshold | Hysteresis before committing | about 10px |
| Translucent chrome | `backdrop-filter` layer | content scrolls under |

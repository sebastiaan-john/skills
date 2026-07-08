# Accessibility Rules

Prefer native HTML first. Add ARIA only when native semantics cannot express the interaction.

## Critical Checks

- Every interactive control has an accessible name.
- Icon-only buttons use `aria-label` or `aria-labelledby`; decorative icons use `aria-hidden`.
- Inputs, selects, and textareas are labeled.
- Links have meaningful text.
- Interactive elements are reachable by keyboard.
- Focus is visible and restored after modal/dialog close.
- Dialogs trap focus, set initial focus, and close with Escape when appropriate.
- Do not use `tabindex` greater than `0`.
- Do not use `div` or `span` as buttons if a native `button` works.

## Forms

- Field errors are linked with `aria-describedby`.
- Invalid fields set `aria-invalid`.
- Required fields are announced.
- Helper text is associated with the field.
- Disabled submit actions explain what must happen before submission.
- Critical form errors use `aria-live` or equivalent status messaging.

## States And Feedback

- Loading regions expose useful status when the wait is meaningful.
- Expandable controls use `aria-expanded` and `aria-controls`.
- Hover-only content has a keyboard path.
- Disabled states do not rely on color alone.
- Contrast is sufficient for text, icons, focus rings, and controls.

## Media And Motion

- Meaningful images have useful alt text; decorative images use empty alt text or are hidden.
- Video with speech has captions when relevant.
- Non-essential motion respects `prefers-reduced-motion`.
- Avoid autoplaying media with sound.

## Common Fixes

```html
<!-- Icon-only button -->
<button aria-label="Close">
  <svg aria-hidden="true">...</svg>
</button>

<!-- Field error -->
<input id="email" aria-describedby="email-error" aria-invalid="true" />
<p id="email-error">Enter a valid email address.</p>
```

## Boundaries

- Do not add ARIA that conflicts with native semantics.
- Do not migrate UI libraries unless requested.
- Prefer focused fixes over broad rewrites.

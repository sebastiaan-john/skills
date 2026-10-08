# Accessibility Details

Keyboard support, focus behavior, screen-reader semantics, touch targets, reduced motion, and inclusive input paths.

**Skip when:** The rule would weaken native semantics, keyboard access, visible focus, text clarity, or assistive technology behavior. Accessibility details are baseline quality, not optional polish.

## 1. Keep a visible focus ring on every focusable element
The focus ring is the only landmark keyboard users have to know which element Enter will activate. `outline: none` with no replacement strands them. Leave the default as a floor; you can still customize color, offset, and radius for a focus ring that fits the design without trading away affordance.
```css
:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 2px;
  border-radius: 4px;
}
```

## 2. Reduce animation for frequent features
Tools invoked dozens of times a day should prioritize speed over spectacle. Delight fades with repetition, and motion can trigger vestibular discomfort. Honor `prefers-reduced-motion` per the reduced motion section of `../motion.md`: replace movement with short opacity or color transitions rather than zeroing every duration globally.

## 3. Describe what a link does, not just "here"
A screen reader can read links out of context, in isolation from surrounding prose, so "Click here" tells the user nothing. State the destination and any side effect (opens a new tab, downloads a file) so the link makes sense on its own.
```html
<a href="/report.pdf" download>
  Annual report <span class="sr-only">(PDF, opens download)</span>
</a>
<a href="https://example.com" target="_blank" rel="noopener">
  Docs <span class="sr-only">(opens in new tab)</span>
</a>
```

## 4. Make email addresses both clickable and copyable
A displayed email address has two jobs: launch the user's mail client, and let them grab the raw address. Wire the text as a `mailto:` link and pair it with a copy-to-clipboard icon, so neither workflow forces the other.
```html
<span class="email">
  <a href="mailto:hi@example.com">hi@example.com</a>
  <button aria-label="Copy email address"
          onclick="navigator.clipboard.writeText('hi@example.com')">⧉</button>
</span>
```

## 5. Make collapsed content findable with Cmd+F
Sections hidden with `display: none` or plain `hidden` are invisible to browser find-in-page, forcing users to expand everything to search. `hidden="until-found"` keeps content visually collapsed but searchable. On a match the browser reveals the section, fires `beforematch` (hook it for animation/state), scrolls in, and highlights. Degrades gracefully where unsupported.
```html
<details>
  <summary>Section Title</summary>
  <div hidden="until-found">
    Content that can be found with Cmd+F
  </div>
</details>
```

## 6. Bind global shortcuts to the right window
Keyboard shortcuts attached to `window` silently break when the component is rendered in an iframe, pop-out window, or React portal. The listener lives on the parent window, not the one the UI is in. Resolve the owning window from a mounted node so the shortcut works in any context.
```jsx
useEffect(() => {
  const win = ref.current?.ownerDocument.defaultView || window;
  const onKey = (e) => {
    if (e.metaKey && e.key === "d") { e.preventDefault(); toggleTheme(); }
  };
  win.addEventListener("keydown", onKey);
  return () => win.removeEventListener("keydown", onKey);
}, []);
```

## 7. Minimum hit areas
WCAG 2.5.8 (AA) requires a 24px target or one of its exceptions; 44px is 2.5.5 (AAA) and the usual touch target. Extend the target beyond the visible glyph with padding or a pseudo-element on a wrapper or the button, never on an `<input>`, rather than enlarging the icon itself.
```css
.icon-btn { position: relative; }
.icon-btn::after {
  content: "";
  position: absolute;
  inset: -12px; /* pushes a 20px icon to a 44px target */
}
```

## 8. Preserve meaningful parts in truncation
Assistive tech reads the rendered string, so truncation must keep the load-bearing segments. For file paths, clip the middle and keep the start and filename rather than cutting off the end.
```css
.path { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; direction: rtl; text-align: left; }
```

## 9. Offer single-key shortcuts as alternatives
In specialized tools, offer single-key shortcuts alongside modifier combos. Chording is physically costly for users with motor limitations; a bare key cuts the effort. Scope them so they don't fire while typing in inputs.
```js
document.addEventListener("keydown", (e) => {
  if (e.target.matches("input, textarea, [contenteditable]")) return;
  if (e.key === "/") openSearch();
});
```

## 10. Accept natural language as an accessible input path
Calendar pickers and complex widgets are hard to operate with a screen reader or keyboard alone. Accept plain text ("next friday", "in 3 days") as a parallel input path so the feature stays reachable without the widget.
```html
<input type="text" placeholder="e.g. next friday" aria-label="Due date, type a date or phrase">
```

## 11. Link every label to its input

Wire `<label for="id">` to the input's `id` so clicking the label focuses the control. HTML does this natively, so don't break it. It enlarges the hit target and is required for screen-reader association.

```html
<label for="email">Email</label> <input id="email" type="email" />
```

## 12. Make every interaction keyboard-reachable

Every control must be focusable and operable without a pointer: Tab reaches it, Enter/Space activates it, Esc dismisses. Verify by unplugging the mouse and completing the whole form. Custom widgets need `tabindex` and key handlers.

## 13. Respect CJK composition state

Track `compositionstart`/`compositionend` and ignore Enter or single-letter shortcuts while composing. IME methods (Pinyin, Romaji) pre-fill letters and use Enter to confirm a pending candidate. Acting on those keydowns submits or filters mid-word for CJK users.

```js
let composing = false;
input.addEventListener("compositionstart", () => (composing = true));
input.addEventListener("compositionend", () => (composing = false));
input.addEventListener("keydown", (e) => {
	if (e.key === "Enter" && !composing) submit();
});
```

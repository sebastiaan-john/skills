# The switcher

The control that flips between variants ([UI.md](UI.md), param `__variant`) or states ([STATES.md](STATES.md), param `__state`). It sits over the thing being judged, so build the spec below and leave it alone. The double underscore keeps the param clear of anything the app's layout reads.

## Deliberately outside the design system

Never style the switcher with the project's tokens, fonts, or colors. One that looks native to the product becomes part of what you are looking at.

One dark neutral surface, the system font stack, and no project variables. It does not follow the theme, because dark reads as chrome over both light and dark pages.

## Behavior

- It sets the search param and reads the active key back from it, through the framework's router (`router.replace` on Next, `navigate` on React Router) so the URL is the source of truth and every variant or state is a link you can send someone.
- Left and right arrows step through the keys, wrapping at the ends. Number keys 1 to 9 jump to the first nine directly.
- `H` hides and shows the switcher, for screenshots and recordings.
- Key handling ignores events with a modifier key, events already `defaultPrevented`, and events from inputs, textareas, selects, and contenteditable elements.
- The active button carries `aria-pressed="true"`, and the container carries a label.
- Switching is instant, with no transition, and keeps the scroll position.
- The active key does not reset on resize. Never render the switcher conditionally on viewport width.
- Hidden in production builds: gate on `process.env.NODE_ENV !== 'production'` or the project's equivalent, so a stray merge cannot ship it.

## Structure

One button per key, in the order the branch listed them, each labelled with its name rather than a letter.

```html
<nav class="proto-switcher" aria-label="Variants">
  <button type="button" data-key="quiet" aria-pressed="true">Quiet</button>
  <button type="button" data-key="editorial" aria-pressed="false">Editorial</button>
  <button type="button" data-key="dense" aria-pressed="false">Dense</button>
</nav>
```

## Placement and styling

Fixed, bottom centre, above everything the page can stack. On a narrow viewport it stays 16px from each edge and scrolls sideways, so every key stays reachable, and arrow keys scroll the active button into view. Where the piece under judgment sits at the bottom of the viewport, move the switcher to top centre and say so.

```css
.proto-switcher {
  all: unset;
  position: fixed;
  bottom: max(24px, env(safe-area-inset-bottom));
  left: 50%;
  translate: -50% 0;
  z-index: 9999;
  display: flex;
  gap: 2px;
  max-width: calc(100vw - 32px);
  overflow-x: auto;
  scrollbar-width: none;
  padding: 4px;
  border-radius: 999px;
  background: rgb(20 20 20 / 0.9);
  box-shadow: inset 0 0 0 1px rgb(255 255 255 / 0.1), 0 8px 24px rgb(0 0 0 / 0.25);
  font: 13px/1 system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  user-select: none;
}

.proto-switcher button {
  all: unset;
  flex: none;
  padding: 7px 14px;
  border-radius: 999px;
  font: inherit;
  color: rgb(255 255 255 / 0.6);
  cursor: pointer;
}

.proto-switcher button:hover {
  color: rgb(255 255 255 / 0.85);
}

.proto-switcher button[aria-pressed="true"] {
  background: rgb(255 255 255 / 0.14);
  color: rgb(255 255 255);
}

.proto-switcher button:focus-visible {
  outline: 2px solid rgb(255 255 255 / 0.7);
  outline-offset: 2px;
}
```

`all: unset` keeps the project's global button and nav styles out. In a framework, keep the class names and the structure and change only the rendering syntax. Put it in one shared component so every branch reuses it.
